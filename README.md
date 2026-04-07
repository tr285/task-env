---
title: Grid Game OpenEnv
emoji: 🎮
colorFrom: blue
colorTo: purple
sdk: docker
app_file: app.py
pinned: false
---

# 🎮 Grid Game OpenEnv

## Description
A mini-game RL environment where an agent navigates a grid to reach a goal.

## API
- POST /reset
- POST /step
- GET /state

## Reward
- -1 per step
- +10 for reaching goal

## Tasks
- Easy: reach goal
- Medium: fewer steps
- Hard: reach in <10 steps