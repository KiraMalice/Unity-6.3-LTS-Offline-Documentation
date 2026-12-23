---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Jobs.JobHandle.CompleteAll.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Jobs.JobHandle.CompleteAll.html"
source_sha256: 96f9d5d39dd41c5fcc1f92d005e02d0ce1262fe429c3e9dce7e4f7bd53ff9e4a
---

# [JobHandle](Unity.Jobs.JobHandle.md).CompleteAll

## Declaration

```csharp
public static void CompleteAll(ref Unity.Jobs.JobHandle job0,
ref Unity.Jobs.JobHandle job1);
```

## Declaration

```csharp
public static void CompleteAll(ref Unity.Jobs.JobHandle job0,
ref Unity.Jobs.JobHandle job1,
ref Unity.Jobs.JobHandle job2);
```

## Declaration

```csharp
public static void CompleteAll(NativeArray<JobHandle> jobs);
```

### Description

Ensures that all jobs have completed.

The job system automatically prioritizes all the given jobs and any of its dependencies to run first in the queue, then attempts to execute all
the jobs if they aren't executing on the worker threads yet. It completes as soon as all referenced jobs have completed.
