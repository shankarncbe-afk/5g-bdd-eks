from behave import given, when, then

@given('AMF is reachable')
def step_amf_reachable(context):
    print("AMF reachable")

@when('UE sends registration request')
def step_registration_request(context):
    print("UE registration request sent")

@then('AMF should accept registration')
def step_registration_accept(context):
    print("Registration accepted")
