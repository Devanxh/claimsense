#!/usr/bin/env python3
"""Thin wrapper around the Adaption SDK (pip install "adaption>=0.7.0").

Method names follow docs.adaptionlabs.ai (AutoScientist quickstart + Adaptive Data docs).
Check `python3 -c "import adaption; help(adaption.Adaption)"` if a call fails — the SDK is young.

  export ADAPTION_API_KEY=pt_live_...
  python3 scripts/adaption_pipeline.py models
  python3 scripts/adaption_pipeline.py invent --rows 50 --estimate        # cost check, no charge
  python3 scripts/adaption_pipeline.py invent --rows 50                   # small pilot
  python3 scripts/adaption_pipeline.py upload data/train/train.csv        # raw CSV: prompt,completion
  python3 scripts/adaption_pipeline.py train <dataset_id> --model Qwen/Qwen3.5-4B
  python3 scripts/adaption_pipeline.py status <run_id>
  python3 scripts/adaption_pipeline.py download <run_id> models/run.tgz
"""
import argparse
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load_dotenv():
    env = ROOT / ".env"
    if env.exists():
        for line in env.read_text().splitlines():
            if "=" in line and not line.lstrip().startswith("#"):
                k, v = line.split("=", 1)
                os.environ.setdefault(k.strip(), v.strip())


def client():
    load_dotenv()
    try:
        from adaption import Adaption
    except ImportError:
        sys.exit('Install the SDK first:  pip install "adaption>=0.7.0"')
    if not os.environ.get("ADAPTION_API_KEY"):
        sys.exit("Set ADAPTION_API_KEY (Adaption app > Settings > API keys)")
    return Adaption()


def show(obj):
    if hasattr(obj, "model_dump"):
        obj = obj.model_dump()
    print(json.dumps(obj, indent=2, default=str, ensure_ascii=False))


def cmd_models(_):
    show(client().autoscientist.list_models())


LANG_SPECS = {
    "en": "every document entirely in English (Indian English conventions). Label language = en.",
    "hi": "every document written mainly in Hindi (Devanagari script): headings, field labels, notes and advice "
          "in Devanagari, with English medical terms, drug names and test names mixed in as real Indian hospitals do. "
          "Patient and hospital names may be in Devanagari; the completion keeps them as written. Label language = hi "
          "or mixed. Diagnoses and procedures in the completion are always in English.",
    "hinglish": "every document in Hinglish: Hindi written in Latin script mixed with English "
                "(e.g. 'Mareez ko 3 din se tez bukhar', 'dawai time pe lena', 'bill ka bhugtan ho gaya'). "
                "Every document must contain at least 4 lines of Hinglish (history, notes, advice, remarks or "
                "billing notes), not just an English bill. Label language = hinglish.",
    # Targeted batches, aimed at the errors seen in the 60-document benchmark (Dec 7)
    "hi-hard": "every document almost entirely in Hindi (Devanagari script), as small hospitals, clinics and chemists in "
               "UP, Bihar, MP, Rajasthan and Uttarakhand write them: headings, labels, diagnoses, procedure names, "
               "advice and line items in Devanagari (e.g. 'निदान: डेंगू रक्तस्रावी ज्वर', 'मूत्र मार्ग संक्रमण', "
               "'लेप्रोस्कोपिक हर्निया ऑपरेशन'). In about 40% of documents the age, dates or amounts use Devanagari digits "
               "(५४ वर्ष, ₹ ४,७५०). Most patient names carry a title (श्री, श्रीमती, कुमारी, सुश्री) that the completion drops. "
               "In about 30% of documents the patient's sex is not stated anywhere and there is no gendered title, so "
               "gender is null. Some documents list two or three separate conditions in one line ('मधुमेह व उच्च रक्तचाप'), "
               "which become separate diagnosis entries. Completion diagnoses and procedures are always the standard "
               "English medical names. Label language = hi.",
    "hard": "documents in English (50%) and Hinglish (50%) that are hard to label: hedged or provisional diagnoses "
            "('? dengue', 'suggestive of fatty liver', 'r/o typhoid') that become 'Probable ...'; one line listing "
            "several conditions that become separate diagnoses, next to compound conditions that stay one "
            "('gastroenteritis with dehydration'); names with titles (Mr., Mrs., Smt., Shri, Baby, Master) that the "
            "completion drops; about 30% with no stated sex and no gendered title, so gender is null; bills with a "
            "bare 'Date' but no admission/discharge labels, so those dates are null; advance and balance lines that "
            "are not net_payable. Label language = en or hinglish to match each document.",
}


def cmd_invent(a):
    prompt = (ROOT / "prompts" / "invent_dataset_prompt.txt").read_text(encoding="utf-8")
    prompt = prompt.split("---", 1)[1].strip()  # drop the usage header
    if a.lang:
        # One language per batch: Adaption otherwise collapses the mix to English.
        start = prompt.index("- Languages:")
        end = prompt.index("\n", start)
        prompt = prompt[:start] + "- Language: " + LANG_SPECS[a.lang] + prompt[end:]
    show(client().datasets.invent(
        name=f"claimsense-{a.lang or 'mix'}-{a.rows}",
        dataset_prompt=prompt, rows=a.rows, estimate=a.estimate))


def cmd_upload(a):
    ds = client().datasets.upload_file(
        a.path,
        processing_mode="raw",
        column_mapping={"prompt": "prompt", "completion": "completion"},
    )
    show(ds)


def cmd_train(a):
    kwargs = {"dataset_id": a.dataset_id, "training_method": "instruction"}
    if a.model:
        kwargs["model"] = a.model
    if a.target_win_rate:
        kwargs["target_win_rate"] = a.target_win_rate
    if a.max_iterations:
        kwargs["max_iterations"] = a.max_iterations
    run = client().autoscientist.create(**kwargs)
    show(run)
    print(f"\nrun id: {run.id}  (python3 scripts/adaption_pipeline.py status {run.id})")


def cmd_fetch(a):
    """Wait for an invented/adapted dataset and save it as JSONL."""
    c = client()
    show(c.datasets.wait_for_completion(a.dataset_id, timeout=3600))
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    Path(a.out).write_bytes(c.datasets.download(a.dataset_id, file_format="jsonl").read())
    print(f"saved {a.out}")


def cmd_status(a):
    show(client().autoscientist.get(a.run_id))


def cmd_download(a):
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    with client().autoscientist.with_streaming_response.download(a.run_id) as resp:
        resp.stream_to_file(a.out)
    print(f"saved {a.out}  ->  tar -xzf {a.out} -C models/adapter")


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("models").set_defaults(fn=cmd_models)

    p = sub.add_parser("invent")
    p.add_argument("--rows", type=int, default=50)
    p.add_argument("--estimate", action="store_true", help="quote credits only")
    p.add_argument("--lang", choices=list(LANG_SPECS), help="generate one language per batch")
    p.set_defaults(fn=cmd_invent)

    p = sub.add_parser("upload")
    p.add_argument("path")
    p.set_defaults(fn=cmd_upload)

    p = sub.add_parser("train")
    p.add_argument("dataset_id")
    p.add_argument("--model", help="e.g. Qwen/Qwen3.5-4B, Qwen/Qwen3.5-2B (run `models` for the live list)")
    p.add_argument("--target-win-rate", type=float)
    p.add_argument("--max-iterations", type=int)
    p.set_defaults(fn=cmd_train)

    p = sub.add_parser("fetch")
    p.add_argument("dataset_id")
    p.add_argument("out")
    p.set_defaults(fn=cmd_fetch)

    p = sub.add_parser("status")
    p.add_argument("run_id")
    p.set_defaults(fn=cmd_status)

    p = sub.add_parser("download")
    p.add_argument("run_id")
    p.add_argument("out")
    p.set_defaults(fn=cmd_download)

    a = ap.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
