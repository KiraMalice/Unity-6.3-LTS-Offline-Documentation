---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.NewObjectA.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.NewObjectA.html"
source_sha256: c1e14ce3857398a44ea89f4641383a2a6260dcea1fff86612514c0e8d2d36119
---

# [AndroidJNI](AndroidJNI.md).NewObjectA

## Declaration

```csharp
public static IntPtr NewObjectA(IntPtr clazz,
IntPtr methodID,
jvalue* args);
```

### Description

Constructs a new Java object. The method ID indicates which constructor method to invoke. This ID must be obtained by calling GetMethodID() with <init> as the method name and void (V) as the return type.

Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
