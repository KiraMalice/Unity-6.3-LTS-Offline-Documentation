---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Android.Gradle.Packaging.AddExclude.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Android.Gradle.Packaging.AddExclude.html"
source_sha256: 2d6baf7177bfc2b0471c3842197378a7e5bb5b5b3734af0704f7d619cb93c5ef
---

# [Packaging](Unity.Android.Gradle.Packaging.md).AddExclude

## Declaration

```csharp
public Unity.Android.Gradle.PropertyString AddExclude(string value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| value | Packaging option value. |

### Returns

**PropertyString**
The added packaging option.

### Description

Adds an "exclude {value}" property.

For more information about the file, see Android's documentation: [exclude](https://developer.android.com/reference/tools/gradle-api/com/android/build/api/dsl/Packaging#exclude(kotlin.String))
