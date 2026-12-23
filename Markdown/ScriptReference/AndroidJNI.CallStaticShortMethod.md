---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.CallStaticShortMethod.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.CallStaticShortMethod.html"
source_sha256: d01eb3acd0a8675ed997e1b8e9a6bb5f2faab422c53cbf776224211631100a69
---

# [AndroidJNI](AndroidJNI.md).CallStaticShortMethod

## Declaration

```csharp
public static short CallStaticShortMethod(IntPtr clazz,
IntPtr methodID,
jvalue[] args);
```

### Description

Invokes the specified `methodID` static method on a Java object, optionally passing in an array of arguments (`args`).

Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
