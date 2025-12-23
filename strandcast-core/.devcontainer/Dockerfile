FROM python:3.11-slim

# Install basic tools
RUN apt-get update && apt-get install -y git curl procps && rm -rf /var/lib/apt/lists/*

# Create non-root user
RUN useradd -m -s /bin/bash vscode

# Set up working directory
WORKDIR /workspace

# Copy requirements if they exist (though usually mounted)
# COPY requirements.txt /tmp/pip-tmp/
# RUN pip3 --disable-pip-version-check --no-cache-dir install -r /tmp/pip-tmp/requirements.txt \
#    && rm -rf /tmp/pip-tmp

# Switch to non-root user
USER vscode
