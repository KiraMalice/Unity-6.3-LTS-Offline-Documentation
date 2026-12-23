---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.CallObjectMethod.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.CallObjectMethod.html"
source_sha256: ec48a6b92e95d0f5bda24b896c3ccecf498e5da83379544ff9f020e363866874
---

# [AndroidJNI](AndroidJNI.md).CallObjectMethod

## Declaration

```csharp
public static IntPtr CallObjectMethod(IntPtr obj,
IntPtr methodID,
jvalue[] args);
```

### Description

Calls a Java instance method defined by `methodID`, optionally passing an array of arguments (`args`) to the method.

This method returns a reference to a `java.lang.Object`, or a subclass thereof.  
  
Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
