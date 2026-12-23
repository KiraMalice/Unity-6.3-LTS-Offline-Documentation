---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.AttachCurrentThread.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.AttachCurrentThread.html"
source_sha256: bc8f9b0efe7f2fff77b3cd720edb251cd8bb39162063253c2571b71cbdeb8f22
---

# [AndroidJNI](AndroidJNI.md).AttachCurrentThread

## Declaration

```csharp
public static int AttachCurrentThread();
```

### Description

Attaches the current thread to a Java (Dalvik) VM.

A thread must be attached to the VM before any other JNI calls can be made.  
  
Returns 0 on success; returns a negative number on failure.  
  
Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
