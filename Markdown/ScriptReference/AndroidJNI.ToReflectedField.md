---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.ToReflectedField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.ToReflectedField.html"
source_sha256: f5f2ffb9629039d177c7befcbb1b729f20fd2e6623c7f8fa7ca8f6836ab4fd2f
---

# [AndroidJNI](AndroidJNI.md).ToReflectedField

## Declaration

```csharp
public static IntPtr ToReflectedField(IntPtr clazz,
IntPtr fieldID,
bool isStatic);
```

### Description

Converts a field ID derived from cls to a `java.lang.reflect.Field` object.

Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
