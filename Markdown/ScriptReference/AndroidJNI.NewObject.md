---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.NewObject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.NewObject.html"
source_sha256: 1b38026d227d54d1c7648695092f38dec904bf0bf8b610f0810016ad2d10e772
---

# [AndroidJNI](AndroidJNI.md).NewObject

## Declaration

```csharp
public static IntPtr NewObject(IntPtr clazz,
IntPtr methodID,
jvalue[] args);
```

### Description

Constructs a new Java object. The method ID indicates which constructor method to invoke. This ID must be obtained by calling GetMethodID() with <init> as the method name and void (V) as the return type.

Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
