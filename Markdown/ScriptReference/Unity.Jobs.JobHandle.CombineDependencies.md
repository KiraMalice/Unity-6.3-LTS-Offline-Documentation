---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Jobs.JobHandle.CombineDependencies.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Jobs.JobHandle.CombineDependencies.html"
source_sha256: f3dd9a5860e84de717666e4e8f5eba4eee66f2eb148bfe97b74821dba47d010b
---

# [JobHandle](Unity.Jobs.JobHandle.md).CombineDependencies

## Declaration

```csharp
public static Unity.Jobs.JobHandle CombineDependencies(Unity.Jobs.JobHandle job0,
Unity.Jobs.JobHandle job1);
```

## Declaration

```csharp
public static Unity.Jobs.JobHandle CombineDependencies(Unity.Jobs.JobHandle job0,
Unity.Jobs.JobHandle job1,
Unity.Jobs.JobHandle job2);
```

## Declaration

```csharp
public static Unity.Jobs.JobHandle CombineDependencies(NativeArray<JobHandle> jobs);
```

## Declaration

```csharp
public static Unity.Jobs.JobHandle CombineDependencies(NativeSlice<JobHandle> jobs);
```

### Description

Combines multiple dependencies into a single dependency.

All job schedule methods for [IJob](Unity.Jobs.IJob.md) or [IJobParallelFor](Unity.Jobs.IJobParallelFor.md) job types take a single dependency. Sometimes you might need to express dependencies
against multiple running jobs at the same time. Use this method to combine a set of dependencies into a single dependency that can be passed to a job.

```csharp
// Schedule 3 jobs, jobs a and b can run in parallel to each other,
// job c will only run once both jobA and jobB has completed

// Schedule job a
var jobA = new MyJob(...);
var jobAHandle = jobA.Schedule();

// Schedule job b
var jobB = new MyJob(...);
var jobBHandle = jobB.Schedule();

// For job c, combine dependencies of job a and b
// Then use that for scheduling the next job
var jobC = new DependentJob(...);
var dependency = JobHandle.CombineDependencies(jobAHandle, jobBHandle);
jobC.Schedule(dependency);
```
