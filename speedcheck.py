#!/usr/bin/env python3
"""Website Speed Checker — by Abu Talha / Cyber Solution BD. Measure website response time and size."""
import time,urllib.request
def check(url):
    t=time.time();r=urllib.request.urlopen(url,timeout=15);body=r.read()
    return {"url":url,"status":r.status,"seconds":round(time.time()-t,2),"kb":round(len(body)/1024,1)}
def main():
    import argparse,json;a=argparse.ArgumentParser();a.add_argument("url");x=a.parse_args();print(json.dumps(check(x.url),indent=2))

if __name__=="__main__":main()
