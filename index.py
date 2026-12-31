"""Vercel serverless entry point for Arrakis Pulse.

Re-exports the existing Flask application instance from run.py without
creating a duplicate instance or starting the local development server.
"""

from run import app
