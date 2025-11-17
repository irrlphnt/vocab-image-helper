"""Command-line interface for the image helper."""

import argparse
import sys
from vocab_image_helper.server import main


def cli():
    """CLI entry point."""
    sys.exit(main())


if __name__ == '__main__':
    cli()

