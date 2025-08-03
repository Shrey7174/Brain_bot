import { createContext, useState } from "react";
import run from "../config/gemini";

export const Context = createContext();

const ContextProvider = (props) => {
  const [input, setInput] = useState('');
  const [recentPrompt, setRecentPrompt] = useState('');
  const [prevPrompts, setPrevPrompts] = useState([]);
  const [showResult, setShowResult] = useState(false);
  const [loading, setLoading] = useState(false);
  const [resultData, setResultData] = useState('');
  const [responses, setResponses] = useState([]);

  const newChat = () => {
    setLoading(false)
    setShowResult(false)
}

  const formatResponse = (response) => {
    if (!response) return '';

    if (response.startsWith("## ")) {
      response = response.substring(3);
    }

    const responseArray = response.split("**");
    let formattedResponse = "";
    for (let i = 0; i < responseArray.length; i++) {
      formattedResponse += i % 2 === 0 ? responseArray[i] : "<b>" + responseArray[i] + "</b>";
    }
    return formattedResponse.split("*").join("<br/>");
  };

  const onSent = async (prompt) => {

    setLoading(true);
    setShowResult(true);
    setRecentPrompt(input);

    let response;
    if(prompt !== undefined){
        response = await run(prompt)
        setRecentPrompt(prompt)
    }
    else{
        setPrevPrompts((prevPrompts) => [...prevPrompts, input]);
        setRecentPrompt(input)
        response = await run(input)
    }

      const formattedResponse = response ? formatResponse(response) : "No response received.";
      const newResponse = { prompt: input, response: formattedResponse };
      setResponses((prevResponses) => [...prevResponses, newResponse]);
      setResultData(formattedResponse);
    

    setLoading(false);
    setInput("");
  };

  const contextValue = {
    prevPrompts,
    setPrevPrompts,
    onSent,
    setRecentPrompt,
    recentPrompt,
    showResult,
    loading,
    resultData,
    responses,
    input,
    setInput,
    newChat,
    formatResponse
  };

  return (
    <Context.Provider value={contextValue}>{props.children}</Context.Provider>
  );
};

export default ContextProvider;