# Constraint-Based Team Allocation System

## Overview

A Python program that assigns 20 students to five college
event teams based on their skills and compatibility with
other students.

I built this project to explore how programming can be used
to solve practical allocation problems involving multiple
constraints.

## Skills Considered

- Technical skills
- Leadership
- Volunteering
- Previous experience

Each student's skillset is represented using a four-digit
binary string.

For example, 1101 represents a student with technical skills,
leadership skills and previous experience.

## Events

1. Coding Challenge
2. Robotics Exhibition
3. Hackathon
4. Tech Quiz
5. Innovation Expo

## How It Works

- Accepts student names and skillsets.
- Categorises students according to their skills.
- Accepts pairs of students who cannot be on the same team.
- Checks compatibility before assigning students.
- Prevents students from being assigned to multiple teams.
- Uses a greedy approach to form teams.
- Displays the final team assignments.

## Execution

    python3 main.py

## What I Learnt

- Working with lists and nested lists.
- List comprehensions.
- Functions and conditional statements.
- Binary representation of attributes.
- Greedy allocation algorithms.
- Implementing constraints in a program.

## Limitations

- Currently designed for 20 students and five teams.
- Team allocation depends on the order of student selection.
- The greedy approach does not guarantee an optimal allocation.
- Some students may remain unassigned.
- Some teams may not have all the required skills.
- Compatibility input requires further improvement.

## Future Improvements

- Support variable numbers of students and teams.
- Improve input validation.
- Ensure balanced team sizes.
- Implement backtracking for better team allocation.
- Introduce event-specific skill requirements.
