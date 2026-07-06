# Read the doc: https://huggingface.co/docs/hub/spaces-sdks-docker
# you will also find guides on how best to write your Dockerfile

FROM python:3.9

RUN useradd -m -u 1000 user
USER user
ENV PATH="/home/user/.local/bin:$PATH"

WORKDIR /app

COPY --chown=user ./requirements.txt requirements.txt
RUN pip install --no-cache-dir --upgrade -r requirements.txt

COPY --chown=user . /app

# Create data directory for persistent storage
RUN mkdir -p /data

EXPOSE 8501

CMD ["streamlit", "run", "BotUI.py", "--server.port=8501", "--server.address=0.0.0.0"]
