---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Android.Gradle.JniLibs.UseLegacyPackaging.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Android.Gradle.JniLibs.UseLegacyPackaging.html"
source_sha256: 6b4f387955974e6c3211b4dcd42898a57382d17ffba6b656321734733f4851c1
---

# [JniLibs](Unity.Android.Gradle.JniLibs.md).UseLegacyPackaging

## Declaration

```csharp
public Unity.Android.Gradle.PropertyBoolean UseLegacyPackaging;
```

### Description

Whether to use the legacy convention of compressing all .so files in the APK. If null, .so files will be uncompressed and page-aligned when minSdk >= 23.

For more information about the element, see Android's documentation: [useLegacyPackaging element](https://developer.android.com/reference/tools/gradle-api/com/android/build/api/dsl/JniLibsPackaging#useLegacyPackaging())
