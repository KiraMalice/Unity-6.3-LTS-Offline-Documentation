---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Audio.AudioSampleProvider.SetSampleFramesOverflowNativeHandler.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Audio.AudioSampleProvider.SetSampleFramesOverflowNativeHandler.html"
source_sha256: 12854ced07b46dd8dad5cb09f0e0c2fab91eb2788d506543ffd8092910b9bbd9
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [AudioSampleProvider](Experimental.Audio.AudioSampleProvider.md).SetSampleFramesOverflowNativeHandler

## Declaration

```csharp
public void SetSampleFramesOverflowNativeHandler(Experimental.Audio.AudioSampleProvider.SampleFramesEventNativeFunction handler,
IntPtr userData);
```

### Parameters

| Parameter | Description |
| --- | --- |
| handler | Pointer to the function to invoke when the event is emitted. |
| userData | User data to be passed to the handler when invoked. The actual C type is void\*. |

### Description

Set the native event handler for events emitted when the internal sample frame buffer overflows.
