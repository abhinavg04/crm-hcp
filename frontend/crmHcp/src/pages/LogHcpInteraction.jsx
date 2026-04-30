import React, { useState } from 'react';
import { useDispatch, useSelector } from 'react-redux';
import {
  updateField,
  addMaterial,
  addSample,
  addChatMessage,
  updateState,
  resetForm
} from '../features/hcpInteraction/hcpInteractionSlice';
import { submitHcpInteraction, sendChatInteraction } from '../services/api';
import { 
  FiMic, 
  FiSearch, 
  FiPlus, 
  FiSmile, 
  FiMeh, 
  FiFrown,
  FiChevronDown,
  FiCalendar,
  FiClock,
  FiMessageSquare
} from 'react-icons/fi';
import { BiBot } from 'react-icons/bi';

export default function LogHcpInteraction() {
  const dispatch = useDispatch();
  const formData = useSelector((state) => state.hcpInteraction);
  const [chatInput, setChatInput] = useState('');
  const [isChatLoading, setIsChatLoading] = useState(false);

  const handleInputChange = (e) => {
    const { name, value } = e.target;
    dispatch(updateField({ field: name, value }));
  };

  const handleLogInteraction = async () => {
    await submitHcpInteraction(formData);
    alert("Interaction logged successfully!");
    dispatch(resetForm());
  };

  const handleChatLog = async () => {
    if (!chatInput.trim() || isChatLoading) return;
    
    const messageToSend = chatInput;
    dispatch(addChatMessage({ text: messageToSend, sender: 'user' }));
    setChatInput('');
    setIsChatLoading(true);

    try {
      const response = await sendChatInteraction(messageToSend, formData);
      
      if (response.updated_state) {
        dispatch(updateState(response.updated_state));
      }
      
      if (response.response_text) {
        dispatch(addChatMessage({ text: response.response_text, sender: 'ai' }));
      }
    } catch (error) {
      console.error("Chat Error:", error);
      const errorMsg = error.message.includes('HTTP error') 
        ? `Server error (${error.message}). Please check if the backend is running correctly.`
        : "Could not connect to the server. Please ensure the backend is running on port 8000.";
      dispatch(addChatMessage({ text: errorMsg, sender: 'ai' }));
    } finally {
      setIsChatLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-slate-50 p-6 md:p-8 font-sans text-slate-800">
      <div className="max-w-7xl mx-auto">
        <h1 className="text-2xl font-bold text-slate-800 mb-6">Log HCP Interaction</h1>
        
        <div className="flex flex-col lg:flex-row gap-6">
          
          {/* Left Pane - Interaction Details */}
          <div className="flex-1 bg-white rounded-xl shadow-sm border border-slate-200 overflow-hidden">
            <div className="bg-slate-50 border-b border-slate-200 px-6 py-4">
              <h2 className="text-base font-semibold text-slate-800">Interaction Details</h2>
            </div>
            
            <div className="p-6 space-y-6">
              
              {/* Row 1: HCP Name & Interaction Type */}
              <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                <div>
                  <label className="block text-sm font-medium text-slate-700 mb-1">HCP Name</label>
                  <input 
                    type="text" 
                    name="hcpName"
                    value={formData.hcpName}
                    onChange={handleInputChange}
                    placeholder="Search or select HCP..." 
                    className="w-full px-4 py-2 border border-slate-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-blue-500 outline-none transition-shadow"
                  />
                </div>
                <div>
                  <label className="block text-sm font-medium text-slate-700 mb-1">Interaction Type</label>
                  <div className="relative">
                    <select 
                      name="interactionType"
                      value={formData.interactionType}
                      onChange={handleInputChange}
                      className="w-full px-4 py-2 border border-slate-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-blue-500 outline-none appearance-none transition-shadow bg-white"
                    >
                      <option>Meeting</option>
                      <option>Call</option>
                      <option>Email</option>
                    </select>
                    <FiChevronDown className="absolute right-4 top-1/2 -translate-y-1/2 text-slate-400 pointer-events-none" />
                  </div>
                </div>
              </div>
              
              {/* Row 2: Date & Time */}
              <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                <div>
                  <label className="block text-sm font-medium text-slate-700 mb-1">Date</label>
                  <div className="relative">
                    <input 
                      type="date" 
                      name="date"
                      value={formData.date}
                      onChange={handleInputChange}
                      className="w-full px-4 py-2 border border-slate-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-blue-500 outline-none transition-shadow bg-white"
                    />
                  </div>
                </div>
                <div>
                  <label className="block text-sm font-medium text-slate-700 mb-1">Time</label>
                  <div className="relative">
                    <input 
                      type="time" 
                      name="time"
                      value={formData.time}
                      onChange={handleInputChange}
                      className="w-full px-4 py-2 border border-slate-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-blue-500 outline-none transition-shadow bg-white"
                    />
                  </div>
                </div>
              </div>

              {/* Attendees */}
              <div>
                <label className="block text-sm font-medium text-slate-700 mb-1">Attendees</label>
                <input 
                  type="text" 
                  name="attendees"
                  value={formData.attendees}
                  onChange={handleInputChange}
                  placeholder="Enter names or search..." 
                  className="w-full px-4 py-2 border border-slate-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-blue-500 outline-none transition-shadow"
                />
              </div>

              {/* Topics Discussed */}
              <div>
                <label className="block text-sm font-medium text-slate-700 mb-1">Topics Discussed</label>
                <div className="relative">
                  <textarea 
                    name="topicsDiscussed"
                    value={formData.topicsDiscussed}
                    onChange={handleInputChange}
                    placeholder="Enter key discussion points..." 
                    rows="3"
                    className="w-full px-4 py-3 border border-slate-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-blue-500 outline-none transition-shadow resize-none"
                  ></textarea>
                  <button className="absolute bottom-3 right-3 p-1.5 text-slate-400 hover:text-blue-500 hover:bg-blue-50 rounded-md transition-colors">
                    <FiMic size={18} />
                  </button>
                </div>
                <button className="mt-2 text-sm font-medium text-slate-600 hover:text-blue-600 flex items-center gap-1.5 transition-colors">
                   <FiMic className="text-slate-400" /> Summarize from Voice Note (Requires Consent)
                </button>
              </div>

              {/* Materials & Samples */}
              <div className="border-t border-slate-200 pt-6">
                <h3 className="text-sm font-semibold text-slate-800 mb-4">Materials Shared / Samples Distributed</h3>
                
                <div className="space-y-4">
                  <div className="border border-slate-200 rounded-lg p-4">
                    <div className="flex justify-between items-center mb-2">
                      <label className="text-sm font-medium text-slate-700">Materials Shared</label>
                      <button className="flex items-center gap-1.5 text-xs font-medium text-slate-600 border border-slate-300 rounded-md px-3 py-1.5 hover:bg-slate-50 transition-colors">
                        <FiSearch size={14} /> Search/Add
                      </button>
                    </div>
                    <div className="flex flex-wrap gap-2">
                      {formData.materialsShared.length > 0 ? (
                        formData.materialsShared.map((item, idx) => (
                          <span key={idx} className="bg-blue-50 text-blue-700 px-2 py-1 rounded text-xs border border-blue-100">{item}</span>
                        ))
                      ) : (
                        <p className="text-sm text-slate-500 italic">No materials added.</p>
                      )}
                    </div>
                  </div>

                  <div className="border border-slate-200 rounded-lg p-4">
                    <div className="flex justify-between items-center mb-2">
                      <label className="text-sm font-medium text-slate-700">Samples Distributed</label>
                      <button className="flex items-center gap-1.5 text-xs font-medium text-slate-600 border border-slate-300 rounded-md px-3 py-1.5 hover:bg-slate-50 transition-colors">
                        <FiPlus size={14} /> Add Sample
                      </button>
                    </div>
                    <div className="flex flex-wrap gap-2">
                      {formData.samplesDistributed.length > 0 ? (
                        formData.samplesDistributed.map((item, idx) => (
                          <span key={idx} className="bg-green-50 text-green-700 px-2 py-1 rounded text-xs border border-green-100">{item}</span>
                        ))
                      ) : (
                        <p className="text-sm text-slate-500 italic">No samples added.</p>
                      )}
                    </div>
                  </div>
                </div>
              </div>

              {/* Sentiment */}
              <div>
                <label className="block text-sm font-medium text-slate-700 mb-3">Observed/Inferred HCP Sentiment</label>
                <div className="flex items-center gap-6">
                  <label className="flex items-center gap-2 cursor-pointer group">
                    <input type="radio" name="sentiment" value="Positive" checked={formData.sentiment === 'Positive'} onChange={handleInputChange} className="w-4 h-4 text-blue-600 border-slate-300 focus:ring-blue-500" />
                    <span className="flex items-center gap-1.5 text-sm text-slate-700 group-hover:text-slate-900"><FiSmile className="text-green-500" size={18} /> Positive</span>
                  </label>
                  <label className="flex items-center gap-2 cursor-pointer group">
                    <input type="radio" name="sentiment" value="Neutral" checked={formData.sentiment === 'Neutral'} onChange={handleInputChange} className="w-4 h-4 text-blue-600 border-slate-300 focus:ring-blue-500" />
                    <span className="flex items-center gap-1.5 text-sm text-slate-700 group-hover:text-slate-900"><FiMeh className="text-amber-500" size={18} /> Neutral</span>
                  </label>
                  <label className="flex items-center gap-2 cursor-pointer group">
                    <input type="radio" name="sentiment" value="Negative" checked={formData.sentiment === 'Negative'} onChange={handleInputChange} className="w-4 h-4 text-blue-600 border-slate-300 focus:ring-blue-500" />
                    <span className="flex items-center gap-1.5 text-sm text-slate-700 group-hover:text-slate-900"><FiFrown className="text-red-500" size={18} /> Negative</span>
                  </label>
                </div>
              </div>

              {/* Outcomes */}
              <div>
                <label className="block text-sm font-medium text-slate-700 mb-1">Outcomes</label>
                <textarea 
                  name="outcomes"
                  value={formData.outcomes}
                  onChange={handleInputChange}
                  placeholder="Key outcomes or agreements..." 
                  rows="2"
                  className="w-full px-4 py-3 border border-slate-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-blue-500 outline-none transition-shadow resize-none"
                ></textarea>
              </div>

              {/* Follow-up Actions */}
              <div>
                <label className="block text-sm font-medium text-slate-700 mb-1">Follow-up Actions</label>
                <textarea 
                  name="followUpActions"
                  value={formData.followUpActions}
                  onChange={handleInputChange}
                  placeholder="Enter next steps or tasks..." 
                  rows="2"
                  className="w-full px-4 py-3 border border-slate-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-blue-500 outline-none transition-shadow resize-none"
                ></textarea>
              </div>
              
              {/* AI Suggested Follow-ups */}
              <div className="pt-2">
                 <h4 className="text-xs font-semibold text-slate-500 uppercase tracking-wider mb-2">AI Insights:</h4>
                 <div className="bg-blue-50 border border-blue-100 rounded-lg p-3">
                   <p className="text-xs text-blue-800 leading-relaxed">
                     {formData.followUpActions ? "AI has updated the follow-up actions based on your chat." : "Speak with the assistant to automatically generate follow-ups and insights."}
                   </p>
                 </div>
              </div>

              {/* Submit Button */}
              <div className="pt-6 border-t border-slate-200">
                <button 
                  onClick={handleLogInteraction}
                  disabled={!formData.hcpName || isChatLoading}
                  className="w-full py-4 bg-blue-600 hover:bg-blue-700 disabled:bg-slate-300 disabled:cursor-not-allowed text-white font-bold rounded-xl shadow-lg shadow-blue-200 transition-all transform hover:-translate-y-0.5 active:translate-y-0 flex items-center justify-center gap-2"
                >
                  Save Interaction to CRM
                </button>
              </div>

            </div>
          </div>
          
          {/* Right Pane - AI Assistant */}
          <div className="lg:w-80 xl:w-96 flex flex-col bg-white rounded-xl shadow-sm border border-slate-200 overflow-hidden h-[fit-content] sticky top-6">
            <div className="bg-slate-50 border-b border-slate-200 px-5 py-4 flex items-center gap-2">
              <div className="bg-blue-100 p-1.5 rounded-full">
                <BiBot className="text-blue-600 text-xl" />
              </div>
              <div>
                <h2 className="text-base font-semibold text-slate-800 leading-tight">AI Assistant</h2>
                <p className="text-xs text-slate-500">Log interaction via chat</p>
              </div>
            </div>
            
            <div className="p-5 flex-1 min-h-[300px] max-h-[500px] overflow-y-auto flex flex-col gap-4">
              <div className="bg-white border border-slate-200 p-4 rounded-xl shadow-sm text-sm text-slate-600">
                Log interaction details here (e.g., "Met Dr. Smith, discussed Product X efficacy, positive sentiment, shared brochure") or ask for help.
              </div>
              
              {formData.aiChatMessages.map((msg, idx) => (
                <div key={idx} className={`p-3 rounded-xl max-w-[85%] text-sm ${msg.sender === 'user' ? 'bg-blue-600 text-white self-end rounded-br-none' : 'bg-slate-100 text-slate-800 self-start rounded-bl-none'}`}>
                  {msg.text}
                </div>
              ))}
            </div>
            
            <div className="border-t border-slate-200 p-4 bg-slate-50">
              <div className="flex gap-2">
                <input 
                  type="text" 
                  value={chatInput}
                  onChange={(e) => setChatInput(e.target.value)}
                  onKeyDown={(e) => e.key === 'Enter' && handleChatLog()}
                  placeholder="Describe interaction..." 
                  className="flex-1 px-4 py-2 text-sm border border-slate-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-blue-500 outline-none transition-shadow"
                />
                <button 
                  onClick={handleChatLog}
                  className="px-4 py-2 bg-slate-500 hover:bg-slate-600 text-white text-sm font-medium rounded-lg transition-colors flex items-center gap-1.5"
                >
                  <FiMessageSquare size={16} /> Log
                </button>
              </div>
            </div>
          </div>
          
        </div>
      </div>
    </div>
  );
}
