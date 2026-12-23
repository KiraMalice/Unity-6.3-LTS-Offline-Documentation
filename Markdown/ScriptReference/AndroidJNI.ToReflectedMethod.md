---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.ToReflectedMethod.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.ToReflectedMethod.html"
source_sha256: 766111aa52e2161886a907cd40b8e6b50574b1c8983eed247ddca1c19089ecad
---

# [AndroidJNI](AndroidJNI.md).ToReflectedMethod

## Declaration

```csharp
public static IntPtr ToReflectedMethod(IntPtr clazz,
IntPtr methodID,
bool isStatic);
```

### Description

Converts a method ID derived from clazz to a `java.lang.reflect.Method` or `java.lang.reflect.Constructor` object.

Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
