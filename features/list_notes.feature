Feature: List notes

  Scenario: Get list of notes
    When I request the list of notes
    Then the response status code should be 200
    And the response should contain a list of notes