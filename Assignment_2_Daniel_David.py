# ASSIGNMENT

file_counts = ["120", "95", "135"]                              # From API, CSV, IoT respectively 
file_counts = [int(x) for x in file_counts]
files_processed = 350                                           # Total files processed
avg_time_per_file = 2.45                                        # In seconds 
processing_time = files_processed * avg_time_per_file           # Total processing time in seconds
avg_file_size = 10.5                                            # In megabytes
systems_operational = True             
# String value from a JSON 
# response
data_sources = {"API": "json", "CSV": "csv", "IoT": "xml", "Cloud": "parquet"}
file_sizes = [12.4, 8.9, 15.6, 9.8, 10.2]  
question = ("API" in data_sources)
print(f"File Counts: {file_counts}", type(file_counts))
print(f"Files Processed: {files_processed}", type(files_processed))
print(f"Average Time per File: {avg_time_per_file}", type(avg_time_per_file))
print(f"Processing Time: {processing_time}", type(processing_time)) 
print(f"Average File Size: {avg_file_size}", type(avg_file_size))
print(f"Data Sources: {data_sources}", type(data_sources))
print(f"'API' found in Data Sources: {question}", type(question))






