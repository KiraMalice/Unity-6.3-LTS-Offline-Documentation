---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioSource.GetOutputData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioSource.GetOutputData.html"
source_sha256: 88d77fe4cdbf144ec87e139eb3cc7228fca1ff8fd0ecfa6c689bb4e8b11eabdd
---

# [AudioSource](AudioSource.md).GetOutputData

[Switch to Manual](../Manual/class-AudioSource.md "Go to AudioSource Component in the Manual")

## Declaration

```csharp
public void GetOutputData(float[] samples,
int channel);
```

### Parameters

| Parameter | Description |
| --- | --- |
| samples | The array to populate with audio samples. Its length must be a power of 2. |
| channel | The channel to sample from. |

### Description

Provides a block of the currently playing source's output data.

The array given in the samples parameter will be filled with the requested data.   
  
`AudioSource.GetOutputData` provides access to audio data from a short history window (for example, the last few milliseconds) for analysis purposes. Unity doesn't automatically allocate the buffers required to store this history because doing so would be expensive and memory-intensive. Instead, Unity only allocates buffers and starts to record when you first call this function, on a per-object basis. As a result, the output data will initially be empty until the engine processes sufficient audio to populate the buffer. Please note this function isn't suited for critical or chronological, real-time data analysis or processing, or scenarios where you require low latency.  
  
Additional resources: [AudioSource.GetSpectrumData](AudioSource.GetSpectrumData.md), [AudioListener.GetSpectrumData](AudioListener.GetSpectrumData.md), [AudioListener.GetOutputData](AudioListener.GetOutputData.md).

---

## Declaration

```csharp
Obsolete 


public float[] GetOutputData(int numSamples,
int channel);
```

### Description

*Deprecated Version*. Returns a block of the currently playing source's output data.

This variation of the function allocates a new array each time it is called. Use the Non-alloc version instead for better performance.
