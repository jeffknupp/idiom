FROM ubuntu:devel

ENV DEBIAN_FRONTEND=noninteractive
RUN apt update
RUN apt install -y calibre
RUN apt install -y python3 python3-pip
RUN apt install -y pandoc
RUN apt install -y xzdec wget
RUN apt install -y --no-install-recommends texlive-fonts-recommended \
    texlive-latex-extra \
    texlive-fonts-extra \
    dvipng \
    texlive-latex-recommended \
    texlive-xetex
RUN apt install -y lmodern
RUN tlmgr init-usertree 
RUN mkdir /book
WORKDIR /book
COPY . /book
COPY *.ttf /usr/share/fonts/truetype/
RUN pip3 install -r requirements.txt
CMD make
