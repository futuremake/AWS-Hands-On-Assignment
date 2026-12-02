import subprocess

ENDPOINT = "http://localhost:4566"
BUCKET_NAME = "candidate-automation-bucket"
FILE_PATH = "sample-file.txt"


def run_command(command):
    """Runs a command (given as a list of strings) and prints its output."""
    result = subprocess.run(command, capture_output=True, text=True)
    print(result.stdout)
    if result.returncode != 0:
        print("Error:", result.stderr)
    return result


def main():
    # TO DO: Create the bucket
    # Your task: build the same "aws s3 mb" command you ran by hand in
    # Exercise 03, as a list of strings, and pass it to run_command().
    # Example shape: ["aws", "--endpoint-url=" + ENDPOINT, "s3", "mb", ...]
    string_list_1 = ["aws", "--endpoint-url=" + ENDPOINT, "s3", "mb", "s3://" + BUCKET_NAME]
    run_command(string_list_1)

    # TO DO: Upload the sample file
    # Your task: same idea, using "aws s3 cp" to upload FILE_PATH into the
    # bucket you just created.
    print(" ")
    string_list_2 = ["aws", "--endpoint-url=" + ENDPOINT, "s3", "cp", "./" + FILE_PATH, "s3://" + BUCKET_NAME + "/"]
    run_command(string_list_2)

    # TO DO: List the bucket's contents
    # Your task: use "aws s3 ls" to confirm the upload worked, and print
    # the result.
    string_list_3 = ["aws", "--endpoint-url=" + ENDPOINT, "s3", "ls", "s3://" + BUCKET_NAME]
    run_command(string_list_3)

    # Ernest's Solution: Deleting the bucket object(s) and the bucket.
    
    # Bucket item first:
    string_list_4 = ["aws", "--endpoint-url=" + ENDPOINT, "s3", "rm", "s3://" + BUCKET_NAME + "/" + FILE_PATH]
    run_command(string_list_4)
    print("Bucket item: \"" + FILE_PATH + "\" dumped.\n")

    # Then the bucket:
    string_list_5 = ["aws", "--endpoint-url=" + ENDPOINT, "s3", "rb", "s3://" + BUCKET_NAME]
    run_command(string_list_5)
    print("Bucket: \"" + BUCKET_NAME + "\" trashed.")

    print("\n✅ Automation Run Completed!")


if __name__ == "__main__":
    main()
