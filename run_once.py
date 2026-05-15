from metaflow import Deployer
import time

deployed_flow = Deployer('flow.py').argo_workflows().create()
triggered_run = deployed_flow.trigger()
print(f'Deployed with token {deployed_flow.production_token}. Waiting for flow run to start.', end='\n\n')
while triggered_run.run is None:
    print('.', end='')
    time.sleep(3)
print(end='\n\n')

print(f'Run is {triggered_run.run}. Terminating because this is just a test.', end='\n\n')
triggered_run.terminate()
print(f'Deleting workflow', deployed_flow.name, 'with flow name', deployed_flow.flow_name, end='\n\n')
deployed_flow.delete()
print(f'Done')
