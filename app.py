from flask import Flask, jsonify, render_template, request
import json

app = Flask(__name__)

# Load test cases
with open("generated_test_cases.json", "r") as f:
    test_data = json.load(f)

# Test case generator logic
def generate_test_cases_from_story(user_story):
    """Generate test cases from a user story"""
    
    # Test case generation templates based on story analysis
    generated_cases = []
    
    # Extract basic info
    story_lower = user_story.lower()
    
    # Positive test cases
    positive_cases = [
        {
            "test_case_id": f"TC_AUTO_001",
            "test_case_title": f"Successful execution of {user_story.split('so that')[0].strip().split('I want to')[1].strip() if 'I want to' in user_story else 'main feature'}",
            "test_type": "Positive",
            "preconditions": ["User meets all requirements", "System is functioning normally"],
            "test_steps": [
                "1. Perform the required action",
                "2. Verify system response",
                "3. Confirm successful completion"
            ],
            "test_data": {"scenario": "Valid input"},
            "expected_result": "Action completes successfully without errors"
        },
        {
            "test_case_id": f"TC_AUTO_002",
            "test_case_title": f"Verify positive outcome with valid data",
            "test_type": "Positive",
            "preconditions": ["All prerequisites are met", "Valid test data is available"],
            "test_steps": [
                "1. Enter valid input data",
                "2. Perform the required action",
                "3. Check system feedback"
            ],
            "test_data": {"input_type": "valid", "data_quality": "high"},
            "expected_result": "System processes successfully and provides positive feedback"
        }
    ]
    
    # Negative test cases
    negative_cases = [
        {
            "test_case_id": f"TC_AUTO_003",
            "test_case_title": f"Handling with invalid or missing input",
            "test_type": "Negative",
            "preconditions": ["System is ready", "Invalid data is prepared"],
            "test_steps": [
                "1. Enter invalid or missing data",
                "2. Attempt to perform action",
                "3. Observe error handling"
            ],
            "test_data": {"input_type": "invalid", "data": "empty or malformed"},
            "expected_result": "System displays appropriate error message and prevents action"
        },
        {
            "test_case_id": f"TC_AUTO_004",
            "test_case_title": f"Verify error handling for unauthorized access",
            "test_type": "Negative",
            "preconditions": ["User lacks proper permissions", "Feature requires authentication"],
            "test_steps": [
                "1. Attempt action without proper credentials",
                "2. Submit request",
                "3. Check system response"
            ],
            "test_data": {"permission": "denied", "user_role": "unauthorized"},
            "expected_result": "System denies access and displays security message"
        },
        {
            "test_case_id": f"TC_AUTO_005",
            "test_case_title": f"Handling null or empty values",
            "test_type": "Negative",
            "preconditions": ["Input validation is enabled"],
            "test_steps": [
                "1. Submit form with empty fields",
                "2. Attempt to proceed",
                "3. Check validation messages"
            ],
            "test_data": {"field_value": "null"},
            "expected_result": "System shows required field error and blocks submission"
        }
    ]
    
    # Edge cases
    edge_cases = [
        {
            "test_case_id": f"TC_AUTO_006",
            "test_case_title": f"Boundary value testing",
            "test_type": "Edge",
            "preconditions": ["System has defined limits"],
            "test_steps": [
                "1. Enter minimum boundary value",
                "2. Enter maximum boundary value",
                "3. Test just beyond boundaries"
            ],
            "test_data": {"min_value": "boundary", "max_value": "boundary"},
            "expected_result": "System handles boundary values correctly"
        },
        {
            "test_case_id": f"TC_AUTO_007",
            "test_case_title": f"Performance testing with large dataset",
            "test_type": "Edge",
            "preconditions": ["System can handle bulk operations"],
            "test_steps": [
                "1. Prepare large dataset",
                "2. Execute action with bulk data",
                "3. Monitor performance metrics"
            ],
            "test_data": {"dataset_size": "large", "volume": "1000+ records"},
            "expected_result": "System processes large data within acceptable time limits"
        },
        {
            "test_case_id": f"TC_AUTO_008",
            "test_case_title": f"Cross-browser compatibility",
            "test_type": "Edge",
            "preconditions": ["Feature is web-based"],
            "test_steps": [
                "1. Test on Chrome browser",
                "2. Test on Firefox browser",
                "3. Test on Safari browser"
            ],
            "test_data": {"browsers": ["Chrome", "Firefox", "Safari"]},
            "expected_result": "Feature works consistently across all major browsers"
        },
        {
            "test_case_id": f"TC_AUTO_009",
            "test_case_title": f"Concurrent user testing",
            "test_type": "Edge",
            "preconditions": ["Multiple users can access feature simultaneously"],
            "test_steps": [
                "1. Simulate multiple concurrent users",
                "2. Execute action simultaneously",
                "3. Check data consistency"
            ],
            "test_data": {"concurrent_users": 10, "operations": "same action"},
            "expected_result": "System handles concurrent requests without data corruption"
        }
    ]
    
    generated_cases = positive_cases + negative_cases + edge_cases
    
    return {
        "user_story": user_story,
        "generated_test_cases": generated_cases,
        "total_cases": len(generated_cases),
        "status": "success"
    }

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/test-cases', methods=['GET'])
def get_test_cases():
    """Get all test cases"""
    return jsonify(test_data['test_cases'])

@app.route('/api/test-cases/<test_id>', methods=['GET'])
def get_test_case(test_id):
    """Get specific test case by ID"""
    for tc in test_data['test_cases']:
        if tc['test_case_id'] == test_id:
            return jsonify(tc)
    return jsonify({"error": "Test case not found"}), 404

@app.route('/api/summary', methods=['GET'])
def get_summary():
    """Get test case summary statistics"""
    test_cases = test_data['test_cases']
    positive = [tc for tc in test_cases if tc['test_type'] == 'Positive']
    negative = [tc for tc in test_cases if tc['test_type'] == 'Negative']
    edge = [tc for tc in test_cases if tc['test_type'] == 'Edge']
    
    return jsonify({
        "feature": test_data['feature'],
        "actor": test_data['actor'],
        "total": len(test_cases),
        "positive": len(positive),
        "negative": len(negative),
        "edge": len(edge),
        "positive_percentage": (len(positive) * 100) // len(test_cases),
        "negative_percentage": (len(negative) * 100) // len(test_cases),
        "edge_percentage": (len(edge) * 100) // len(test_cases)
    })

@app.route('/api/filter/<test_type>', methods=['GET'])
def filter_by_type(test_type):
    """Filter test cases by type"""
    filtered = [tc for tc in test_data['test_cases'] if tc['test_type'] == test_type]
    return jsonify(filtered)

@app.route('/api/metadata', methods=['GET'])
def get_metadata():
    """Get metadata about the test cases"""
    return jsonify({
        "feature": test_data['feature'],
        "actor": test_data['actor'],
        "user_story": test_data['user_story']
    })

@app.route('/api/generate-test-cases', methods=['POST'])
def generate_test_cases():
    """Generate test cases from user story"""
    data = request.get_json()
    user_story = data.get('user_story', '')
    
    if not user_story:
        return jsonify({"error": "User story is required"}), 400
    
    result = generate_test_cases_from_story(user_story)
    return jsonify(result)

if __name__ == '__main__':
    print("Starting Test Case UI Server...")
    print("Access the application at: http://localhost:5000")
    app.run(debug=True, port=5000)
