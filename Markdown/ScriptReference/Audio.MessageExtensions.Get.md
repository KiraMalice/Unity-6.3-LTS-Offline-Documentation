---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.MessageExtensions.Get.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.MessageExtensions.Get.html"
source_sha256: 5711aaa32c2186fa93c00d969c9e0f4aac114be8a4b0f0cffb7f91e492d8bf0f
---

# [MessageExtensions](Audio.MessageExtensions.md).Get

## Declaration

```csharp
public static T Get(ref VersionControl.Message message);
```

### Parameters

| Parameter | Description |
| --- | --- |
| message | The message to evaluate. |

### Description

Return the inner reference sent.

This is an overload to specifically extract managed classes sent through messages.
  
  
Additional resources: ProcessorInstance.Message.Get
