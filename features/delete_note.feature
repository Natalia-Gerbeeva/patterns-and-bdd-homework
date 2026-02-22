Feature: Delete note by id

  Scenario: Delete note by valid id
    Given the note payload with title "Seed" and content "Seed content"
    When I send a request to create the note
    Then the response status code should be 200
    When I delete the note by id
    Then the response status code should be 200

  Scenario: Delete note by non-existing id
    Given a non-existing note id
    When I delete the note by id
    Then the response status code should be 404