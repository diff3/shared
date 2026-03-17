# shared

Reusable utilities shared across DSL, proxy, and server.

## Purpose

This module contains generic, dependency-free helpers that can be safely used
by all components.

## Allowed

- Logging
- Config loading
- File and path utilities

## Not allowed

- Protocol logic (DSL-specific)
- Network logic (proxy-specific)
- Game logic (server-specific)
- Anything that depends on DSL/proxy/server

## Rule of thumb

If it cannot be reused in a completely different project, it does not belong here.

## Structure

- Logger.py
- ConfigLoader.py
- FileUtils.py
- PathUtils.py

## Philosophy

shared = stable, boring, reusable

If something becomes complex or context-aware, move it out.
