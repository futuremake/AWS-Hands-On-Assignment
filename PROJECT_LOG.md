# Resource AWS Hands-On Assignment - Revature Mini-Project

By Ernest Niiquaye

Started on October 26th, 2026 Monday, at 11:30pm.

## 01 - Basic-Setup:
This is the first part of the mini-project.

## October 27th, 2026 Tuesday:
1. Part one is completed. There were a few things worth mentioning though. 

2. First, Docker had to be started up before doing anything, by opening "Docker Desktop".

3. Second, when running "curl http://localhost:4566/health", there was a security warning: "Script Execution Risk". To reduce the risk of running unsafe scripts, the "-UseBasicParsing" switch was added to the end of the command. 

4. Third, the "aws configure" command was used to set the dummy credentials.

### 02 - How-Floci-Works
This is the second part of the mini-project.

1. The exercise was a success. Information about "s3 buckets", "ec2 instances", and "rds databases" were checked in the floci emulator. Then, The health/connectivity of the system was checked, and it was good.

### 03 - s3-Hands-On
This is the Third part of the mini-project.

1. The exercise was a success. A bucket was created in Floci, and a file was successfully uploaded inside, then downloaded back into the project files. Versioning was also successfully done.

2. For the versioning exercise, the "downloaded-copy.txt" file was used, instead of "sample-file.txt". The exercise was still successful.

### 04 - EC2-Hands-On
This is the fourth part of the project.

The Exercise was completed, but with significant issues along the way. 

1. First, the "Instance ID" of the created instance could not be stored in a variable, but it was shown shortly after creation. So, the developer just used that.

2. Second, the command "docker ps | grep floci" did not work, so the command "docker container ls" was used instead.

3. Third, when launching a second instance by parsing "--user-data" with commands to output information to "echo_message.txt", nothing was output. Then, the Developer attempted to output instance information to "echo_messsage.txt" using the "describe-instances" command, and it worked. However, the data was encoded. To decode it, the Developer used the command "certutil -decode echo_message.txt echo_message_decoded2.txt" to send the decoded information to "echo_message_decoded2.txt" (the output file cannot exist already).

## October 28th, 2026 Wednesday:

### 05 - RDS-Hands-On
This is the fifth part of the project.

1. "PostgreSQL" was downloaded on the developer's computer to do Project-05.
    However, to use "psql" on the command line, the "path" on Windows 11 must 
    be manually set to the following: "C:\Program Files\PostgreSQL\14\bin" and 
    "C:\Program Files\PostgreSQL\9.5\lib". How to do this can be found at
    this link:

    "https://stackoverflow.com/questions/30401460/postgres-psql-not-recognized-as-an-internal-or-external-command".

2. "psql" can now be used on the command line and the Visual Studio code 
    terminal. However, when running the command
    "psql -h <endpoint-address> -p <port> -U postgres -d postgres", I was
    Unable to connect with the server, even though I knew it was running.
    The following error code comes up:
    
    "psql: error: connection to server at "172.19.0.2", port 7001 failed: Connection timed out (0x0000274C/10060)
        Is the server running on that host and accepting TCP/IP connections?"
    
    I tried altering "postgresql.conf" and "pg_hba.conf" to enable
    connectivity, as suggested by these links:

    "https://stackoverflow.com/questions/73760536/postgres-remote-connection-fails-psql-error-connection-to-server-at-server"
    
    and,
    
    "https://serverfault.com/questions/697187/postgresql-connection-timed-out".

    Perhaps the problem involves Identity and Access Management (IAM) issues?
    
    The connectivity problems can be handled later, due to time constraints.

### 06 - Bonus-Python-Automation
This is the sixth part of the project.

1. The Exercise was a success. Python Automation was used to create a bucket,
    put sample data inside, list the data files, then dump the bucket before
    deleting the bucket. There is only one thing to mention, the spacing of
    the print statements of each operation can be a little cluttered, despite
    the developer's efforts to space things out.

# October 29th, 2026, Thursday:

### 07 - IAM-Hands-On
This is the seventh, and final part of the project.

1. The exercise was a success. The developer was able to create users,
    policies for reading from and writing to storage, attach them to 
    users, and prove their attachment. The developer was also able to
    create roles for lambda functions, and show their existence too.
    This AWS Hands-On-Assignment project version is declared complete 
    for now. Current problems may be fixed in future releases. ;)

