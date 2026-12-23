---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Android.Gradle.Packaging.AddDoNotStrip.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Android.Gradle.Packaging.AddDoNotStrip.html"
source_sha256: f6a4d1ed946976e392784098ceccc5db46a7f416d1ebc12b24bae82ba739cc7e
---

# [Packaging](Unity.Android.Gradle.Packaging.md).AddDoNotStrip

## Declaration

```csharp
public Unity.Android.Gradle.PropertyString AddDoNotStrip(string value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| value | Packaging option value. |

### Returns

**PropertyString**
The added packaging option.

### Description

Adds a "doNotStrip {value}" property.

For more information about the file, see Android's documentation: [doNotStrip](https://developer.android.com/reference/tools/gradle-api/com/android/build/api/dsl/Packaging#doNotStrip())
