import os
import sys
from pathlib import Path
import pandas as pd
import streamlit as st

sys.path.append(str(Path(__file__).parent))
from engine import diagnose
from checker import check_case

ROOT = Path(__file__).parents[1]
st.set_page_config(page_title='NetSage AI', page_icon='🌐', layout='wide')
st.title('🌐 NetSage AI')
st.caption('Human-in-the-Loop Automated Network Diagnostic Platform')

df = pd.read_csv(ROOT / 'data' / 'cases.csv')
audit_reviews = pd.DataFrame([
    ['NET-001', 'Accepted', 'Interface was administratively down.'],
    ['NET-007', 'Edited', 'Reviewer added verification of both trunk ends.'],
    ['NET-011', 'Edited', 'Reviewer restricted the ACL permit.'],
    ['NET-019', 'Rejected', 'Topology changed; route evidence needed re-check.'],
    ['NET-024', 'Edited', 'Reviewer preserved guest isolation.'],
], columns=['case_id', 'decision', 'reason'])

if 'decisions' not in st.session_state:
    st.session_state.decisions = {}

case_id = st.sidebar.selectbox('Select troubleshooting case', df.case_id.tolist())
st.sidebar.divider()
st.sidebar.subheader('Dataset coverage')
st.sidebar.metric('Cases', len(df))
st.sidebar.metric('Issue types', df.concept_tag.nunique())
st.sidebar.metric('Reviewed this session', len(st.session_state.decisions))

st.subheader('Project Dashboard')
a, b, c, d = st.columns(4)
a.metric('Total Cases', len(df))
b.metric('Issue Categories', df.concept_tag.nunique())
c.metric('Documented Model Agreement', '76.6%')
d.metric('Responsible AI Audit Cases', len(audit_reviews))
with st.expander('Issue-type distribution', expanded=False):
    counts = df.concept_tag.value_counts().rename_axis('Issue Type').reset_index(name='Cases')
    st.bar_chart(counts.set_index('Issue Type'))
with st.expander('Responsible AI review summary', expanded=False):
    st.dataframe(audit_reviews, use_container_width=True, hide_index=True)

case = df[df.case_id == case_id].iloc[0].to_dict()
st.divider()
st.header(f"{case_id} — {case['symptom']}")
left, right = st.columns(2)
with left:
    st.subheader('Lab Context')
    st.write(case['topology_note'])
    st.subheader('Show-command Evidence')
    st.code(case['show_outputs'])
    st.subheader('Case Metadata')
    st.write({'Severity': case['severity'], 'OSI Layer': case['osi_layer'], 'Concept': case['concept_tag']})
with right:
    st.subheader('Deterministic Pre-check')
    deterministic = check_case(case)
    st.json(deterministic)
    st.subheader('AI Diagnosis')
st.info(
    'AI Diagnostic Engine active — evidence-based structured diagnosis. '
    'Recommendations are reviewed by a human before deployment.'
)
result = diagnose(case)
st.json(result)

st.divider()
st.subheader('Human Review Gate')
decision = st.radio('Decision', ['Accepted', 'Edited', 'Rejected'], horizontal=True)
edited = st.text_area('Reviewer note / edited command', value=result.get('next_command', ''))
if st.button('Save Review'):
    st.session_state.decisions[case_id] = {'decision': decision, 'reviewer_note': edited}
    st.success('Review saved. No configuration command is executed automatically.')

st.divider()
st.subheader('Fix & Verification Workflow')
st.markdown('Diagnose → Human Review → Apply fix in the lab → Re-run show/ping commands → Verify.')
st.info('NetSage AI does not execute configuration commands automatically.')
if case_id == 'NET-001':
    st.info('NET-001 verification: after approval, verify with `show ip interface brief` and an end-to-end ping from VLAN 30 to Server1.')

st.caption('Safety control: AI recommendations require human approval before deployment.')
