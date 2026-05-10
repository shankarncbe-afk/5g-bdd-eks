Feature: 5G UE Registration

  Scenario: UE successfully registers to AMF
    Given AMF is reachable
    When UE sends registration request
    Then AMF should accept registration
