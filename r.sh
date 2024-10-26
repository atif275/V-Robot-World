#!/bin/sh

docker run -d -p2222:22 -p 10101:10101 -p 5900:5900 -p 18080-18180:18080-18180 -v `pwd`:/code -v `pwd`/logs:/logs flatlandbx 


