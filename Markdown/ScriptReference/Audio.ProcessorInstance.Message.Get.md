---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.ProcessorInstance.Message.Get.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.ProcessorInstance.Message.Get.html"
source_sha256: 90224bf32f3db5cb6d32607010934c8dcc256a4811242ffd3cefda0eefef2250
---

**Removed**

# [ProcessorInstance.Message](Audio.ProcessorInstance.Message.md).Get

## Declaration

```csharp
Obsolete 


public ref T Get();
```

### Description

Return a reference to the inner piece of data. You can modify this and the effects will be visible to the
original message sender.

Use ProcessorInstance.Message.Is to figure out if you can call this function with a particular type.
