(function () {
  "use strict";

  var activeRecognition = null;
  var activeRecorder = null;
  var activeStream = null;
  var activeButton = null;
  var activeForm = null;
  var activeInput = null;
  var activeUtterance = null;
  var activeSpeakerButton = null;
  var recordingBaseText = "";
  var finalTranscript = "";
  var interimTranscript = "";
  var recognitionError = "";
  var manuallyStopped = false;
  var pendingMicRequest = false;
  var transcriptionInProgress = false;
  var useRecorderFallback = false;

  function recognitionConstructor() {
    return window.SpeechRecognition || window.webkitSpeechRecognition || null;
  }

  function speechSynthesisAvailable() {
    return "speechSynthesis" in window && "SpeechSynthesisUtterance" in window;
  }

  function getInput(button) {
    var form = button && button.closest("form");
    if (!form) return null;
    return form.querySelector("textarea:not([disabled]), input[type='text']:not([disabled])");
  }

  function statusNode(form) {
    if (!form) return null;
    var parent = form.parentNode || form;
    var status = parent.querySelector(":scope > .voice-status");
    if (!status) {
      status = document.createElement("small");
      status.className = "voice-status";
      status.setAttribute("role", "status");
      status.setAttribute("aria-live", "polite");
      parent.insertBefore(status, form.nextSibling);
    }
    return status;
  }

  function showMessage(form, message) {
    var status = statusNode(form);
    if (status) status.textContent = message || "";
  }

  function setMicButton(button, listening) {
    if (!button) return;
    button.classList.toggle("listening", listening);
    button.setAttribute("aria-pressed", listening ? "true" : "false");
    button.textContent = listening ? "■" : "🎙";
    button.setAttribute("aria-label", listening ? "Stop voice recording" : "Start voice input");
    button.title = listening ? "Tap to stop recording" : "Tap to start voice input";
  }

  function clearMic(button) {
    setMicButton(button || activeButton, false);
    activeRecognition = null;
    activeRecorder = null;
    activeStream = null;
    activeButton = null;
    activeForm = null;
    activeInput = null;
    recordingBaseText = "";
    pendingMicRequest = false;
    transcriptionInProgress = false;
  }

  function insertTranscript(input, transcript, form, baseText) {
    var phrase = String(transcript || "").trim();
    if (!phrase || !input) return false;
    input.value = [String(baseText === undefined ? recordingBaseText : baseText).trim(), phrase].filter(Boolean).join(" ");
    input.dispatchEvent(new Event("input", { bubbles: true }));
    showMessage(form, "Your words are ready. Review them, then press Send.");
    return true;
  }

  function finishRecognition(recognition) {
    if (recognition !== activeRecognition) return;
    var form = activeForm;
    var input = activeInput;
    var baseText = recordingBaseText;
    var transcript = (finalTranscript + " " + interimTranscript).trim();
    var error = recognitionError;
    var stopped = manuallyStopped;
    clearMic();

    if (error) {
      showMessage(form, error);
    } else if (!insertTranscript(input, transcript, form, baseText)) {
      showMessage(form, stopped
        ? "Recording stopped, but no words were captured. Check microphone access and try again."
        : "No speech was detected. Tap the microphone, wait for Listening, then speak clearly.");
    }
  }

  function speechRecognitionError(code) {
    var errors = {
      "not-allowed": "Microphone permission is blocked. Allow microphone access for Chrome and this website.",
      "service-not-allowed": "Browser speech recognition is unavailable. Tap the microphone again to use audio transcription instead.",
      "no-speech": "No speech was detected. Check microphone permission, then try speaking again.",
      "audio-capture": "The browser cannot access a microphone. Check your device microphone permission.",
      "network": "Browser speech recognition could not connect. Tap the microphone again to use audio transcription instead.",
      "aborted": "Recording was cancelled."
    };
    return errors[code] || ("Speech recognition error: " + (code || "unknown error") + ".");
  }

  function startSpeechRecognition(button, form, input, Constructor) {
    var recognition;
    try {
      recognition = new Constructor();
      activeRecognition = recognition;
      activeButton = button;
      activeForm = form;
      activeInput = input;
      recordingBaseText = input.value || "";
      finalTranscript = "";
      interimTranscript = "";
      recognitionError = "";
      manuallyStopped = false;
      recognition.lang = navigator.language || "en-US";
      recognition.continuous = true;
      recognition.interimResults = true;
      recognition.maxAlternatives = 1;

      setMicButton(button, true);
      showMessage(form, "Starting microphone…");
      recognition.onstart = function () {
        if (activeRecognition === recognition) {
          showMessage(form, "Listening… speak now. Tap the microphone again when finished.");
        }
      };
      recognition.onresult = function (event) {
        if (activeRecognition !== recognition) return;
        interimTranscript = "";
        for (var i = event.resultIndex; i < event.results.length; i++) {
          var result = event.results[i];
          var phrase = result[0] ? result[0].transcript : "";
          if (result.isFinal) finalTranscript += phrase + " ";
          else interimTranscript += phrase;
        }
        var liveText = (finalTranscript + " " + interimTranscript).trim();
        if (liveText && input) {
          input.value = [recordingBaseText.trim(), liveText].filter(Boolean).join(" ");
          input.dispatchEvent(new Event("input", { bubbles: true }));
          showMessage(form, "Hearing you… tap the microphone again when finished.");
        }
      };
      recognition.onerror = function (event) {
        recognitionError = speechRecognitionError(event.error);
        if (event.error === "network" || event.error === "service-not-allowed") {
          useRecorderFallback = true;
        }
        if (activeRecognition === recognition) showMessage(form, recognitionError);
      };
      recognition.onend = function () {
        finishRecognition(recognition);
      };
      recognition.start();
    } catch (error) {
      if (recognition && activeRecognition === recognition) clearMic(button);
      else setMicButton(button, false);
      var reason = error && error.name === "NotAllowedError"
        ? "Microphone permission was denied. Allow microphone access in your browser settings."
        : "The microphone could not start. Check site permission, then try again.";
      showMessage(form, reason);
    }
  }

  function stopTracks(stream) {
    if (!stream) return;
    stream.getTracks().forEach(function (track) { track.stop(); });
  }

  function recordingFileName(mime) {
    if (mime.indexOf("ogg") !== -1) return "cyberlord-voice-note.ogg";
    if (mime.indexOf("mp4") !== -1 || mime.indexOf("aac") !== -1) return "cyberlord-voice-note.m4a";
    if (mime.indexOf("wav") !== -1) return "cyberlord-voice-note.wav";
    return "cyberlord-voice-note.webm";
  }

  async function startRecorderFallback(button, form, input) {
    if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia || !window.MediaRecorder) {
      showMessage(form, "Voice input is not supported in this browser. Try a current version of Chrome, Edge or Safari.");
      return;
    }

    activeButton = button;
    activeForm = form;
    activeInput = input;
    recordingBaseText = input.value || "";
    pendingMicRequest = true;
    setMicButton(button, true);
    showMessage(form, "Allow microphone access to start voice input…");

    var stream;
    try {
      stream = await navigator.mediaDevices.getUserMedia({ audio: true });
    } catch (error) {
      clearMic(button);
      var message = error && error.name === "NotAllowedError"
        ? "Microphone permission was denied. Allow microphone access in your browser settings."
        : "The microphone could not start. Check that one is connected and try again.";
      showMessage(form, message);
      return;
    }

    if (activeButton !== button) {
      stopTracks(stream);
      return;
    }

    pendingMicRequest = false;
    activeStream = stream;
    var recorder;
    try {
      var options = {};
      if (window.MediaRecorder.isTypeSupported) {
        var mimeTypes = ["audio/webm;codecs=opus", "audio/ogg;codecs=opus", "audio/mp4"];
        for (var i = 0; i < mimeTypes.length; i++) {
          if (window.MediaRecorder.isTypeSupported(mimeTypes[i])) {
            options.mimeType = mimeTypes[i];
            break;
          }
        }
      }
      recorder = new MediaRecorder(stream, options);
      activeRecorder = recorder;
      var chunks = [];
      recorder.ondataavailable = function (event) {
        if (event.data && event.data.size) chunks.push(event.data);
      };
      recorder.onerror = function () {
        showMessage(form, "The microphone recording failed. Check microphone access and try again.");
        if (recorder.state === "recording") recorder.stop();
      };
      recorder.onstop = async function () {
        stopTracks(stream);
        setMicButton(button, false);
        transcriptionInProgress = true;
        showMessage(form, "Transcribing your voice…");
        try {
          var mime = recorder.mimeType || "audio/webm";
          var audio = new Blob(chunks, { type: mime });
          if (!audio.size) throw new Error("No audio was captured. Check microphone access and try again.");
          var body = new FormData();
          body.append("audio", audio, recordingFileName(mime));
          var response = await fetch("/api/super-mode/transcribe-audio", {
            method: "POST",
            credentials: "same-origin",
            headers: { "Accept": "application/json" },
            body: body
          });
          var data = await response.json().catch(function () { return {}; });
          if (!response.ok) throw new Error(data.error || "Voice transcription failed. Please try again.");
          if (!insertTranscript(input, data.transcript, form)) {
            throw new Error("No speech was found in that recording. Please try again.");
          }
        } catch (error) {
          showMessage(form, error.message || "Voice transcription failed. Please try again.");
        } finally {
          clearMic(button);
        }
      };
      recorder.start();
      showMessage(form, "Listening… speak now. Tap the microphone again when finished.");
    } catch (error) {
      stopTracks(stream);
      clearMic(button);
      showMessage(form, "The microphone recorder could not start. Check site permission, then try again.");
    }
  }

  function startRecording(button) {
    var form = button.closest("form");
    var input = getInput(button);
    if (!window.isSecureContext) {
      showMessage(form, "Voice input requires a secure connection. Open the HTTPS version of CyberLord.");
      return;
    }
    if (!input) {
      showMessage(form, "Could not find the message box for voice input. Reload the page and try again.");
      return;
    }
    var Constructor = recognitionConstructor();
    if (Constructor && !useRecorderFallback) {
      startSpeechRecognition(button, form, input, Constructor);
      return;
    }
    startRecorderFallback(button, form, input);
  }

  function stopRecording() {
    if (activeRecognition) {
      manuallyStopped = true;
      showMessage(activeForm, "Stopping recording…");
      try {
        activeRecognition.stop();
      } catch (error) {
        finishRecognition(activeRecognition);
      }
      return;
    }
    if (activeRecorder && activeRecorder.state === "recording") {
      showMessage(activeForm, "Stopping recording…");
      try {
        activeRecorder.stop();
      } catch (error) {
        stopTracks(activeStream);
        clearMic();
        showMessage(activeForm, "The recording could not be stopped. Please try again.");
      }
    }
  }

  function bindMic(button) {
    if (button.dataset.voiceBound === "1") return;
    button.dataset.voiceBound = "1";
    button.addEventListener("click", function (event) {
      event.preventDefault();
      event.stopPropagation();
      if (button === activeButton) {
        if (pendingMicRequest) {
          showMessage(activeForm, "Waiting for microphone permission. Please allow access or cancel the browser prompt.");
        } else if (!transcriptionInProgress) {
          stopRecording();
        } else {
          showMessage(activeForm, "Transcribing your voice…");
        }
        return;
      }
      if (activeButton || pendingMicRequest || transcriptionInProgress) {
        showMessage(formFor(button), "Finish the current voice recording before starting another.");
        return;
      }
      startRecording(button);
    });
  }

  function formFor(button) {
    return button && button.closest("form");
  }

  function setSpeakerButton(button, speaking) {
    if (!button) return;
    if (!button.dataset.voiceDefaultLabel) {
      button.dataset.voiceDefaultLabel = button.getAttribute("aria-label") || "Listen to the latest reply";
      button.dataset.voiceDefaultTitle = button.title || "Tap to hear the latest reply";
    }
    button.classList.toggle("speaking", speaking);
    button.setAttribute("aria-pressed", speaking ? "true" : "false");
    button.setAttribute("aria-label", speaking ? "Stop speaking" : button.dataset.voiceDefaultLabel);
    button.title = speaking ? "Tap to stop playback" : button.dataset.voiceDefaultTitle;
    button.textContent = speaking ? "■" : "🔈";
  }

  function stopSpeech() {
    var button = activeSpeakerButton;
    activeUtterance = null;
    activeSpeakerButton = null;
    if (speechSynthesisAvailable()) {
      try {
        window.speechSynthesis.cancel();
      } catch (error) {
        if (button) showMessage(formFor(button), "Could not stop speech playback. Try again.");
      }
    }
    setSpeakerButton(button, false);
  }

  function speak(text, button) {
    if (!speechSynthesisAvailable()) return false;
    var cleaned = String(text || "").replace(/\s+/g, " ").trim().slice(0, 1200);
    if (!cleaned) return false;
    stopSpeech();
    var utterance;
    try {
      utterance = new SpeechSynthesisUtterance(cleaned);
      utterance.lang = navigator.language || "en-US";
      utterance.rate = 1;
      utterance.onend = function () {
        if (activeUtterance !== utterance) return;
        setSpeakerButton(activeSpeakerButton, false);
        activeSpeakerButton = null;
        activeUtterance = null;
      };
      utterance.onerror = function () {
        if (activeUtterance !== utterance) return;
        var activeForm = activeSpeakerButton && activeSpeakerButton.closest("form");
        setSpeakerButton(activeSpeakerButton, false);
        activeSpeakerButton = null;
        activeUtterance = null;
        if (activeForm) showMessage(activeForm, "Speech playback could not start. Check your device sound settings and try again.");
      };
      activeUtterance = utterance;
      activeSpeakerButton = button || null;
      setSpeakerButton(activeSpeakerButton, true);
      window.speechSynthesis.speak(utterance);
      return true;
    } catch (error) {
      activeUtterance = null;
      activeSpeakerButton = null;
      setSpeakerButton(button, false);
      return false;
    }
  }

  function bindSpeaker(button) {
    if (button.dataset.voiceBound === "1") return;
    button.dataset.voiceBound = "1";
    button.addEventListener("click", function (event) {
      event.preventDefault();
      if (!speechSynthesisAvailable()) {
        showMessage(formFor(button), "Speech playback is not supported in this browser.");
        return;
      }
      if (activeSpeakerButton === button) {
        stopSpeech();
        showMessage(formFor(button), "Speech playback stopped.");
        return;
      }
      var root = button.closest(".cl-ai-panel, .tutor-workspace, .lesson-tutor");
      var nodes = root ? root.querySelectorAll(".cl-ai-message.bot:not(.cl-ai-welcome), .tutor-msg.bot, .chat-msg.bot") : [];
      var target = "";
      for (var i = nodes.length - 1; i >= 0; i--) {
        var text = (nodes[i].textContent || "").trim();
        if (text && text !== "Thinking…" && text !== "Searching CyberLord knowledge…") {
          target = text;
          break;
        }
      }
      if (!target) {
        showMessage(formFor(button), "Ask a question first. The reply will be available to listen to here.");
        return;
      }
      if (!speak(target, button)) {
        showMessage(formFor(button), "Speech playback could not start. Check your device sound settings and try again.");
      }
    });
    button.setAttribute("aria-pressed", "false");
  }

  function wire(root) {
    if (!root || !root.querySelectorAll) return;
    if (root.matches && root.matches("[data-mic-btn]")) bindMic(root);
    if (root.matches && root.matches("[data-voice-toggle]")) bindSpeaker(root);
    root.querySelectorAll("[data-mic-btn]").forEach(bindMic);
    root.querySelectorAll("[data-voice-toggle]").forEach(bindSpeaker);
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", function () { wire(document); });
  } else {
    wire(document);
  }
  if (window.MutationObserver && document.body) {
    new MutationObserver(function (mutations) {
      mutations.forEach(function (mutation) {
        mutation.addedNodes.forEach(function (node) {
          if (node.nodeType === 1) wire(node);
        });
      });
    }).observe(document.body, { childList: true, subtree: true });
  }
  window.addEventListener("pagehide", function () {
    stopSpeech();
    stopTracks(activeStream);
  });
})();
