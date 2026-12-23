---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.CallObjectMethodUnsafe.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.CallObjectMethodUnsafe.html"
source_sha256: c6ec4be9a265c206f1b909a0e3b45387dff61fd9d462a8604d311f5a160317da
---

# [AndroidJNI](AndroidJNI.md).CallObjectMethodUnsafe

## Declaration

```csharp
public static IntPtr CallObjectMethodUnsafe(IntPtr obj,
IntPtr methodID,
jvalue* args);
```

### Description

Calls a Java instance method defined by `methodID`, optionally passing an array of arguments (`args`) to the method.

This method returns a reference to a `java.lang.Object`, or a subclass thereof.  
  
Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
