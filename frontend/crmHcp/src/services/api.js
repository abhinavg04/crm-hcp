// Base API structure for future integration
// Could be replaced with RTK Query createApi or a generic Axios instance

const BASE_URL = 'http://localhost:8000/api';

export const submitHcpInteraction = async (data) => {
  try {
    const response = await fetch(`${BASE_URL}/interactions/save`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(data),
    });

    if (!response.ok) {
      throw new Error(`HTTP error! status: ${response.status}`);
    }

    return await response.json();
  } catch (error) {
    console.error("Error saving interaction:", error);
    throw error;
  }
};

export const sendChatInteraction = async (message, currentState) => {
  try {
    const response = await fetch(`${BASE_URL}/chat`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        message: message,
        session_id: 'session-123', // Static for now
        current_state: currentState
      }),
    });

    if (!response.ok) {
      throw new Error(`HTTP error! status: ${response.status}`);
    }

    return await response.json();
  } catch (error) {
    console.error("Error sending chat:", error);
    throw error;
  }
};
