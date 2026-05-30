from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, FieldList, FormField, RadioField
from wtforms.validators import DataRequired, Length

# --- 1. Sub-form for inline Options ---


class OptionForm(FlaskForm):
    # csrf disabled for sub-forms so tokens don't conflict or duplicate needlessly
    class Meta:
        csrf = False

    option_text = StringField(
        'Option Text',
        validators=[DataRequired(), Length(max=100)]
    )


# --- 2. Form to Create a Poll with multiple options ---
class PollCreateForm(FlaskForm):
    question = StringField(
        'Poll Question',
        validators=[DataRequired(), Length(max=255)]
    )

    # FieldList allows you to have a dynamic number of OptionForms
    # We pre-populate it with a minimum of 2 entries by default
    options = FieldList(
        FormField(OptionForm),
        min_entries=2,
        max_entries=10
    )

    submit = SubmitField('Create Poll')


# --- 3. Form for Users to Vote on a Poll ---
class VoteForm(FlaskForm):
    # Coerce=int ensures the submitted ID choice is treated as an integer
    choice = RadioField('Options', coerce=int, validators=[DataRequired()])
    submit = SubmitField('Submit Vote')
