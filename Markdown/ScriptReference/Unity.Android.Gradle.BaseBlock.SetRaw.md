---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Android.Gradle.BaseBlock.SetRaw.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Android.Gradle.BaseBlock.SetRaw.html"
source_sha256: 9e61c89617c44d8cd90d8f26edf089ae200a0ca255d55e95dd0b0105f6632ca0
---

# [BaseBlock](Unity.Android.Gradle.BaseBlock.md).SetRaw

## Declaration

```csharp
public void SetRaw(string rawString);
```

### Parameters

| Parameter | Description |
| --- | --- |
| rawString | Raw string value. |

### Description

Sets a raw string value to this block.

Empty string is a valid value.  
  
Unity throws an exception if:

- This block has child elements.
- The parent element has a raw value set.
- Child elements of this block were already modified in the same script.

To override child elements, first use `Clear()` on this block to clear it.
