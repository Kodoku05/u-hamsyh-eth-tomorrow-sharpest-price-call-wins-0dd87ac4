"""Write a deterministic ETH call without network access."""

import os


CALL = "ETH rallies toward $1,518 tomorrow as the Fed's December 9 rate decision at 2 p.m. ET sparks a relief bid off the $1,247 weekend low after 15 straight sessions of ETF outflows; a UTC daily close below $1,406 kills the call."


def main():
    output_dir = os.environ.get("ETH_CALL_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as output:
        output.write(CALL)


if __name__ == "__main__":
    main()
