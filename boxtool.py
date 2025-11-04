import argparse, json, pathlib
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--config', default='config.json')
    ap.add_argument('cmd', choices=['upload','download','list'])
    ap.add_argument('path')
    args = ap.parse_args()
    cfg = json.load(open(args.config))
    print(f"Would {args.cmd} {args.path} using enterprise {cfg.get('enterpriseID','?')}")
if __name__=='__main__':
    main()
