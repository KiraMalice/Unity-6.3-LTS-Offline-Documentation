---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Android.Gradle.Packaging.AddMerge.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Android.Gradle.Packaging.AddMerge.html"
source_sha256: f2fb31c13d1868a416dcd900ae4ef7e53a872664c394f3a20a431a67dcf776a5
---

# [Packaging](Unity.Android.Gradle.Packaging.md).AddMerge

## Declaration

```csharp
public Unity.Android.Gradle.PropertyString AddMerge(string value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| value | Packaging option value. |

### Returns

**PropertyString**
The added packaging option.

### Description

Adds a "merge {value}" property.

For more information about the file, see Android's documentation: [merge](https://developer.android.com/reference/tools/gradle-api/com/android/build/api/dsl/Packaging#merge(kotlin.String))
