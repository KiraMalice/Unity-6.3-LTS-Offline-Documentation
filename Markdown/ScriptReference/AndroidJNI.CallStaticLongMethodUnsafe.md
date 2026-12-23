---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.CallStaticLongMethodUnsafe.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.CallStaticLongMethodUnsafe.html"
source_sha256: 54854ea3ea6df2b938f0fea186b4a64bc2ee6b584f65c940a5af4233f13c8db3
---

# [AndroidJNI](AndroidJNI.md).CallStaticLongMethodUnsafe

## Declaration

```csharp
public static long CallStaticLongMethodUnsafe(IntPtr clazz,
IntPtr methodID,
jvalue* args);
```

### Description

Invokes the specified `methodID` static method on a Java object, optionally passing in an array of arguments (`args`).

Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
