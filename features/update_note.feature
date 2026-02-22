Feature: Update note by id

  Scenario: Update note by valid id
    Given the note payload with title "Seed" and content "Seed content"
    When I send a request to create the note
    Then the response status code should be 200
    When I update the note with title "Updated" and content "Updated content"
    Then the response status code should be 200
    And the response should contain the correct title

  Scenario: Update note by non-existing id
    Given a non-existing note id
    When I update the note with title "Updated" and content "Updated content"
    Then the response status code should be 404