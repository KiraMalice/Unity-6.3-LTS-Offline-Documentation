---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Audio.AudioSampleProvider.SetSampleFramesAvailableNativeHandler.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Audio.AudioSampleProvider.SetSampleFramesAvailableNativeHandler.html"
source_sha256: 51c29c9dd06cc83042848ca40f46c31d6332d4bc245322611c3f7f0492de0763
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [AudioSampleProvider](Experimental.Audio.AudioSampleProvider.md).SetSampleFramesAvailableNativeHandler

## Declaration

```csharp
public void SetSampleFramesAvailableNativeHandler(Experimental.Audio.AudioSampleProvider.SampleFramesEventNativeFunction handler,
IntPtr userData);
```

### Parameters

| Parameter | Description |
| --- | --- |
| handler | Pointer to the function to invoke when the event is emitted. |
| userData | User data to be passed to the handler when invoked. The actual C type is void\*. |

### Description

Set the native event handler for events emitted when the number of available sample frames crosses the threshold.
