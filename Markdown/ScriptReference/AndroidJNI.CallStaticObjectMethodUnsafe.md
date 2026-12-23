---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.CallStaticObjectMethodUnsafe.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.CallStaticObjectMethodUnsafe.html"
source_sha256: 8b646748a1d8b69ff23774b4cc94697aab6e87a77bfee689720830deecb2c5b0
---

# [AndroidJNI](AndroidJNI.md).CallStaticObjectMethodUnsafe

## Declaration

```csharp
public static IntPtr CallStaticObjectMethodUnsafe(IntPtr clazz,
IntPtr methodID,
jvalue* args);
```

### Description

Invokes the specified `methodID` static method on a Java object, optionally passing in an array of arguments (`args`).

This method returns a reference to a `java.lang.Object`, or a subclass thereof.  
  
Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
