---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.CallStaticBooleanMethod.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.CallStaticBooleanMethod.html"
source_sha256: 37155b99a94744aa83b440f24dce56965de7eeeebfa7eaabdbe366be9f9437b4
---

# [AndroidJNI](AndroidJNI.md).CallStaticBooleanMethod

## Declaration

```csharp
public static bool CallStaticBooleanMethod(IntPtr clazz,
IntPtr methodID,
jvalue[] args);
```

### Description

Invokes the specified `methodID` static method on a Java object, optionally passing in an array of arguments (`args`).

Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
