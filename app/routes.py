from .forms import VoteForm
from flask import Blueprint, render_template, request, redirect, url_for, flash
from app import db

from app.models import Poll, Option
from .forms import PollCreateForm

# Initialize the blueprint
main = Blueprint('main', __name__)

# 1. Home Page - List all polls


@main.route('/')
def index():
    polls = Poll.query.all()
    return render_template('index.html', polls=polls)

# 2. Create Poll Page


@main.route('/poll/new', methods=['GET', 'POST'])
def create_poll():
    form = PollCreateForm()

    if form.validate_on_submit():
        # Create the main Poll instance
        new_poll = Poll(question=form.question.data)

        # Loop through the FieldList data and append Option instances
        for option_data in form.options.data:
            if option_data['option_text'].strip():  # Ensure it's not just spaces
                opt = Option(option_text=option_data['option_text'])
                new_poll.options.append(opt)

        db.session.add(new_poll)
        db.session.commit()
        return redirect(url_for('main.index'))

    return render_template('create_poll.html', form=form)


@main.route('/poll/<int:poll_id>', methods=['GET', 'POST'])
def view_poll(poll_id):
    poll = Poll.query.get_or_404(poll_id)
    form = VoteForm()

    # Dynamically populate the radio button choices: (value, label)
    form.choice.choices = [(opt.id, opt.option_text) for opt in poll.options]

    if form.validate_on_submit():
        # Find the selected option and increment the vote counter
        selected_option = Option.query.get(form.choice.data)
        selected_option.votes += 1
        db.session.commit()

        return redirect(url_for('main.poll_results', poll_id=poll.id))

    return render_template('vote.html', poll=poll, form=form)


@main.route('/poll/<int:poll_id>/results', methods=['GET'])
def poll_results(poll_id):
    # Fetch the poll by its slug, or return a 404 error if it doesn't exist
    poll = Poll.query.filter_by(id=poll_id).first_or_404()

    # Render the results template, passing the poll object containing its related options
    return render_template('poll_results.html', poll=poll)
