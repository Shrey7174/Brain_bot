import React, {useContext} from 'react'
import './Main.css'
import {assets} from '../../assets/assets'
import { Context } from '../../Context/Context'

const Main = () => {

  const{onSent, recentPrompt, showResult, loading, resultData, setInput, input} = useContext(Context)

  return (
    <div className='main'>
        <div className="nav">
            <p>EEG chatbot</p>
            <img src={assets.user_icon}></img>
        </div>

        <div className="main-container">

          {!showResult
          ? <>
              <div className="greet">
                <p><span>Hello, Aaryan</span></p>
                <p>How can I help you today ?</p>
              </div>
            </>
            :<div className='result'>
              <div className="result-title">
                <img src={assets.user_icon} alt="" />
                <p>{recentPrompt}</p>
              </div>

              <div className="result-data">
                <img src={assets.gemini_icon} alt="" />

                {loading
                  ?<div className="loader">
                    <span></span>
                    <span></span>
                    <span></span>
                  </div>
                  :
                <p dangerouslySetInnerHTML={{__html:resultData}}></p>
                }

              </div>
            </div>

          }


          <div className="main-bottom">
            <div className="search-box">
              <input onChange={(e)=>setInput(e.target.value)} onKeyDown={(e) => {if(e.key === 'Enter' && input.trim()){onSent();}}} value={input} type="text" placeholder='Enter a prompt here'></input>
              <div>
                {/* <img src={assets.gallery_icon} alt="" />
                <img src={assets.mic_icon} alt="" /> */}
                {input? <img onClick={()=>onSent()} src={assets.send_icon} alt="error" /> : null }
              </div>
            </div>
          </div>
        </div>
    </div>
  )
}

export default Main
