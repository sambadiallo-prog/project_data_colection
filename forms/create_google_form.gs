/**
 * Creates the "Web Application Evaluation" Google Form automatically.
 * How to use: go to https://script.google.com > New project > paste this code >
 * select the function createEvaluationForm > Run > allow permissions.
 * The links of the new form are printed in the "Execution log".
 */
function createEvaluationForm() {
  var LIKERT = ['Strongly disagree', 'Disagree', 'Neutral', 'Agree', 'Strongly agree'];

  var form = FormApp.create('Web Application Evaluation');
  form.setDescription(
    'This form collects user feedback on the web application developed for the "Data Collection" exam project. ' +
    'It evaluates the quality of the interface, the usefulness and reliability of the features ' +
    '(data scraping, raw data download, data dashboard and access to the forms), the problems encountered ' +
    'and overall satisfaction, in order to identify ways to improve the application. ' +
    'It takes about 5 to 10 minutes to complete.');
  form.setProgressBar(true);
  form.setConfirmationMessage(
    'Thank you for your valuable feedback! Your comments will help us improve the application.');

  // ---------- SECTION 1 (first page, no page break needed) ----------
  form.addSectionHeaderItem().setTitle('Section 1: Evaluator information');
  form.addDateItem().setTitle('1. Evaluation date').setRequired(true);
  form.addTextItem().setTitle('2. Your name (optional)').setRequired(false);
  var roleItem = form.addMultipleChoiceItem().setTitle('3. Your role / profession').setRequired(true);

  // Conditional page: shown only if role = Other
  var pageOtherRole = form.addPageBreakItem().setTitle('Section 1: Evaluator information (other profession)');
  form.addTextItem().setTitle('4. Other profession').setRequired(true);

  var pageS1b = form.addPageBreakItem().setTitle('Section 1: Evaluator information (continued)');
  form.addMultipleChoiceItem().setTitle('5. How did you access the application?')
      .setChoiceValues(['Computer', 'Tablet', 'Smartphone']).setRequired(true);
  var firstTimeItem = form.addMultipleChoiceItem()
      .setTitle('6. Is this your first time using the application?').setRequired(true);

  // Conditional page: shown only if first time = No
  var pagePrevUse = form.addPageBreakItem().setTitle('Section 1: Evaluator information (previous use)');
  form.addMultipleChoiceItem().setTitle('7. How many times have you used it before?')
      .setChoiceValues(['2 to 3 times', '4 to 5 times', 'More than 5 times']).setRequired(true);

  // ---------- SECTION 2 ----------
  var pageS2 = form.addPageBreakItem().setTitle('Section 2: First impression and interface')
      .setHelpText('Indicate how much you agree with each statement.');
  form.addGridItem().setTitle('First impression and interface')
      .setRows([
        '8. The interface is attractive and well designed',
        '9. The application is easy to navigate',
        '10. Menus and buttons are clearly labeled',
        '11. The application loads quickly',
        '12. The application works well on my device'])
      .setColumns(LIKERT).setRequired(true);

  // ---------- SECTION 3 ----------
  form.addPageBreakItem().setTitle('Section 3: Features and performance');
  form.addCheckboxItem().setTitle('13. Which features did you test?')
      .setChoiceValues(['Data collection (scraping)', 'Download', 'Form filling', 'Data dashboard'])
      .setRequired(true);
  form.addGridItem().setTitle('Features and performance')
      .setHelpText('Indicate how much you agree with each statement.')
      .setRows([
        '14. The features meet my needs',
        '15. The features are easy to use',
        '16. The results provided are accurate',
        '17. The application helps me complete my tasks efficiently',
        '18. The instructions and help are clear and useful'])
      .setColumns(LIKERT).setRequired(true);

  // ---------- SECTION 4 ----------
  form.addPageBreakItem().setTitle('Section 4: Problems encountered');
  var problemsItem = form.addMultipleChoiceItem()
      .setTitle('19. Did you encounter any problems or errors?').setRequired(true);

  // Conditional page: shown only if problems = Yes
  var pageProblems = form.addPageBreakItem().setTitle('Section 4: Problems encountered (details)');
  form.addCheckboxItem().setTitle('20. What type(s) of problem(s)?')
      .setChoiceValues(['Loading error', 'Display issue', 'Feature not working', 'Data loss',
                        'Slowness', 'Confusing interface', 'Other'])
      .setRequired(true);
  form.addParagraphTextItem().setTitle('21. Please describe the problem(s) in detail').setRequired(true);

  // ---------- SECTION 5 ----------
  var pageS5 = form.addPageBreakItem().setTitle('Section 5: Overall satisfaction');
  form.addScaleItem().setTitle('22. Overall rating of the application')
      .setHelpText('Rate from 0 to 10. Satisfaction level: 9-10 = Excellent, 7-8 = Very good, ' +
                   '5-6 = Good, 3-4 = Fair, 0-2 = Poor.')
      .setBounds(0, 10).setLabels('Very poor', 'Excellent').setRequired(true);
  form.addMultipleChoiceItem().setTitle('24. Would you recommend this application?')
      .setChoiceValues(['Yes, definitely', 'Yes, probably', 'Maybe', 'Probably not', 'No'])
      .setRequired(true);
  form.addMultipleChoiceItem().setTitle('25. Would you use this application again?')
      .setChoiceValues(['Yes, regularly', 'Yes, occasionally', 'Maybe', 'Probably not', 'No'])
      .setRequired(true);

  // ---------- SECTION 6 ----------
  form.addPageBreakItem().setTitle('Section 6: Suggestions for improvement');
  form.addParagraphTextItem().setTitle('26. What are the main strengths of this application?').setRequired(true);
  form.addParagraphTextItem().setTitle('27. What could be improved?').setRequired(true);
  form.addParagraphTextItem().setTitle('28. What missing features would you like to see added?').setRequired(false);
  form.addParagraphTextItem().setTitle('29. Additional comments or suggestions').setRequired(false);

  // ---------- CONDITIONAL LOGIC (go to section based on answer) ----------
  var roles = ['Student', 'Teacher', 'Researcher', 'Data analyst', 'Developer', 'Project manager'];
  var roleChoices = roles.map(function (r) { return roleItem.createChoice(r, pageS1b); });
  roleChoices.push(roleItem.createChoice('Other', pageOtherRole));
  roleItem.setChoices(roleChoices);

  firstTimeItem.setChoices([
    firstTimeItem.createChoice('Yes', pageS2),
    firstTimeItem.createChoice('No', pagePrevUse)]);

  problemsItem.setChoices([
    problemsItem.createChoice('Yes', pageProblems),
    problemsItem.createChoice('No', pageS5)]);

  Logger.log('Form to share (put this link in the Streamlit app): ' + form.getPublishedUrl());
  Logger.log('Form editor: ' + form.getEditUrl());
}
