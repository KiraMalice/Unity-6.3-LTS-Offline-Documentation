---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioListener.GetOutputData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioListener.GetOutputData.html"
source_sha256: 370247b9ee315e19db561c36297003401369800c5b8528f665d667ba3d3a167f
---

# [AudioListener](AudioListener.md).GetOutputData

[Switch to Manual](../Manual/class-AudioListener.md "Go to AudioListener Component in the Manual")

## Declaration

```csharp
public static void GetOutputData(float[] samples,
int channel);
```

### Parameters

| Parameter | Description |
| --- | --- |
| samples | The array to populate with audio samples. Its length must be a power of 2. |
| channel | The channel to sample from. |

### Description

Provides a block of the listener (master)'s output data.

The array given in the samples parameter will be filled with the requested data.  
  
`GetOutputData` provides access to audio data from a short history window (for example, the last few milliseconds) for analysis purposes. Unity doesn't automatically allocate the buffers required to store this history because doing so would be expensive and memory-intensive. Instead, Unity only allocates buffers and starts to record when you first call this function, on a per-object basis. As a result, the output data will initially be empty until the engine processes sufficient audio to populate the buffer. Please note this function isn't suited for critical or chronological, real-time data analysis or processing, or scenarios where you require low latency.  
  
Additional resources: [AudioListener.GetSpectrumData](AudioListener.GetSpectrumData.md), [AudioSource.GetSpectrumData](AudioSource.GetSpectrumData.md), [AudioSource.GetOutputData](AudioSource.GetOutputData.md).

---

## Declaration

```csharp
Obsolete 


public static float[] GetOutputData(int numSamples,
int channel);
```

### Description

*Deprecated Version*. Returns a block of the listener (master)'s output data.

This variation of the function allocates a new array each time it is called. Use the Non-alloc version instead for better performance.
