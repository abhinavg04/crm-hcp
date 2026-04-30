import { createSlice } from '@reduxjs/toolkit';

const getCurrentDateTime = () => {
  const now = new Date();

  const date = now.toISOString().split('T')[0]; // YYYY-MM-DD
  const time = now.toTimeString().slice(0, 5); // HH:MM

  return { date, time };
};
const { date, time } = getCurrentDateTime();
const initialState = {
  hcpName: '',
  interactionType: 'Meeting',
  date: date,
  time: time,
  attendees: '',
  topicsDiscussed: '',
  materialsShared: [],
  samplesDistributed: [],
  sentiment: 'Neutral',
  outcomes: '',
  followUpActions: '',
  aiChatMessages: [],
};

const hcpInteractionSlice = createSlice({
  name: 'hcpInteraction',
  initialState,
  reducers: {
    updateField: (state, action) => {
      const { field, value } = action.payload;
      state[field] = value;
    },
    addMaterial: (state, action) => {
      state.materialsShared.push(action.payload);
    },
    addSample: (state, action) => {
      state.samplesDistributed.push(action.payload);
    },
    addChatMessage: (state, action) => {
      state.aiChatMessages.push(action.payload);
    },
    updateState: (state, action) => {
      // Merge backend state updates into the frontend state
      return { ...state, ...action.payload };
    },
    resetForm: () => initialState,
  },
});

export const { updateField, addMaterial, addSample, addChatMessage, updateState, resetForm } = hcpInteractionSlice.actions;

export default hcpInteractionSlice.reducer;
