from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = 'your_secret_key_here'

# Define available gamification elements
GAMIFICATION_ELEMENTS = {
    "badges": {
        "label": "Badges",
        "description": "Reward milestones",
        "equity": "Collaboration"
    },
    "leaderboards": {
        "label": "Leaderboards",
        "description": "Display rankings",
        "equity": "Competition"
    },
    "points": {
        "label": "Points",
        "description": "Track progress",
        "equity": "Motivation"
    },
    "story": {
        "label": "Story Narratives",
        "description": "Culturally relevant stories",
        "equity": "Cultural Relevance"
    }
}

@app.route('/')
def landing_page():
    return render_template('landing.html')

@app.route('/select-elements', methods=['GET', 'POST'])
def select_elements():
    if request.method == 'POST':
        selected = request.form.getlist('elements')
        session['selected_elements'] = selected
        return redirect(url_for('customize_elements'))
    return render_template('select_elements.html', elements=GAMIFICATION_ELEMENTS)

@app.route('/customize-elements', methods=['GET', 'POST'])
def customize_elements():
    selected_keys = session.get('selected_elements', [])

    if request.method == 'POST':
        responses = {}
        for key in selected_keys:
            responses[key] = {
                'name': request.form.get(f'{key}_name'),
                'value': request.form.get(f'{key}_value'),
                'equity': request.form.get(f'{key}_equity')
            }
        session['customizations'] = responses
        return redirect(url_for('equity_checklist'))

    selected_data = {key: GAMIFICATION_ELEMENTS[key] for key in selected_keys if key in GAMIFICATION_ELEMENTS}
    return render_template('customize_elements.html', selected_elements=selected_data)

@app.route('/equity-checklist', methods=['GET', 'POST'])
def equity_checklist():
    if request.method == 'POST':
        session['checklist'] = {
            'udl': 'udl' in request.form,
            'accessibility': 'accessibility' in request.form,
            'cultural_materials': 'cultural' in request.form,
            'avoids_stereotypes': 'stereotypes' in request.form,
            'inclusive_change': request.form.get('inclusive_change'),
            'equity_challenges': request.form.get('equity_challenges')
        }
        return redirect(url_for('landing_page'))
    return render_template('equity_checklist.html')

if __name__ == '__main__':
    app.run(debug=True)
