Feature: Project slug generation
  Scenario: Normalize a project name
    Given the title "My Project 42"
    When a slug is generated
    Then the slug is "my-project-42"

  Scenario: Remove Cyrillic and punctuation
    Given the title "Привет!"
    When a slug is generated
    Then the slug is empty

  Scenario: Resolve repeated collisions
    Given the title "Demo"
    And existing slugs "demo,demo-2,demo-4"
    When a unique slug is generated
    Then the slug is "demo-3"

  Scenario: Collapse separators
    Given the title "A -- B!"
    When a slug is generated
    Then the slug is "a-b"
