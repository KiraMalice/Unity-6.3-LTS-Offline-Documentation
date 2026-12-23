---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.CallStaticVoidMethod.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.CallStaticVoidMethod.html"
source_sha256: 9c3137a109ba54bec0088c2943afa8b8852f69e5f58c33bd6ab662dccfd7e87d
---

# [AndroidJNI](AndroidJNI.md).CallStaticVoidMethod

## Declaration

```csharp
public static void CallStaticVoidMethod(IntPtr clazz,
IntPtr methodID,
jvalue[] args);
```

### Description

Invokes the specified `methodID` static method on a Java object, optionally passing in an array of arguments (`args`).

Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
