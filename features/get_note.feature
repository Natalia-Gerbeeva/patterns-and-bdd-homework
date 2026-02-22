Feature: Get note by id

  Scenario: Get note by valid id
    Given the note payload with title "Seed" and content "Seed content"
    When I send a request to create the note
    Then the response status code should be 200
    When I request the note by id
    Then the response status code should be 200

  Scenario: Get note by non-existing id
    Given a non-existing note id
    When I request the note by id
    Then the response status code should be 404