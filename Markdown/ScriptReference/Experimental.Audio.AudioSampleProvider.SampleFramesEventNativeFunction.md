---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Audio.AudioSampleProvider.SampleFramesEventNativeFunction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Audio.AudioSampleProvider.SampleFramesEventNativeFunction.html"
source_sha256: 52fb98fae261bc09f8e684c22568b1a98155e794c2037f37b2ecce020425cdec
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [AudioSampleProvider](Experimental.Audio.AudioSampleProvider.md).SampleFramesEventNativeFunction

## Declaration

```csharp
public delegate void SampleFramesEventNativeFunction(IntPtr userData,
uint providerId,
uint sampleFrameCount);
```

### Parameters

| Parameter | Description |
| --- | --- |
| userData | User data specified when the handler was set. The actual C type is void\*. |
| providerId | Id of the provider. See [AudioSampleProvider.id](Experimental.Audio.AudioSampleProvider-id.md). |
| sampleFrameCount | Number of sample frames available or overflowed, depending on event type. |

### Description

Type that represents the native function pointer for handling sample frame events.

Sample frames events are [AudioSampleProvider.sampleFramesAvailable](Experimental.Audio.AudioSampleProvider-sampleFramesAvailable.md) and [AudioSampleProvider.sampleFramesOverflow](Experimental.Audio.AudioSampleProvider-sampleFramesOverflow.md).  
  
Importing such a function from a native plug-in would be done this way:

```csharp
[DllImport(pluginName, ExactSpelling = true, CallingConvention = CallingConvention.Cdecl)]
private static extern void SampleFramesAvailable(IntPtr userData, uint id, uint sampleFrameCount);
```
