Feature: Create a note

  Scenario: Successfully create a note with valid data
    Given the note payload with title "Test note" and content "This is a note"
    When I send a request to create the note
    Then the response status code should be 200
    And the response should contain the correct title