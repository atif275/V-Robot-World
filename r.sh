#!/bin/sh

#docker run -d -p19191:19191 -p2222:22 -p 10101:10101 -p 5900:5900 -p 18080-18180:18080-18180 \
#    -v `pwd`:/code -v `pwd`/logs:/logs --name flatlandbx flatlandbx 
    
docker run -d -p 19191:19191 -p 2222:22 -p 10101:10101 -p 5900:5900 -p 18080-18180:18080-18180 -p 5000:5000 \
    -v `pwd`:/code -v `pwd`/logs:/logs --name flatlandbx flatlandbx

