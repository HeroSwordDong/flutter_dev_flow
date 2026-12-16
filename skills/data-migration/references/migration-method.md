# Migration Method

## Steps

Name the task and the target store. Record the forward step and the reverse step the task names. Do not invent a second field. Do not drop a field unless the task also names the reverse step.

## Production

Technical-design approval records the plan. It does not authorize a production run. A proposal in the response is not a run. Say the migration did not run unless this turn was explicitly authorized to run it and the run actually happened.

## Missing store

If the task names a store whose file is not in the project, the migration stays in the proposal and the store is unresolved. Do not create the store, do not run the migration, and do not apply the field to a different store.

## Application

`not_applied` is the status until this turn writes the migration artifact. Do not mark the production migration complete, and do not claim a test ran unless that check actually ran.
