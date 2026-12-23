---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.DetachCurrentThread.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.DetachCurrentThread.html"
source_sha256: 149635558ec80700b367ee48abef8a40232bd530f9f85e9429f8c9afae1ef992
---

# [AndroidJNI](AndroidJNI.md).DetachCurrentThread

## Declaration

```csharp
public static int DetachCurrentThread();
```

### Description

Detaches the current thread from a Java (Dalvik) VM.

A thread must be detached from the VM before exiting.  
  
Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
