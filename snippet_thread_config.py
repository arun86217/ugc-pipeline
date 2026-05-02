session = ort.InferenceSession(
    MODEL_PATH,
    providers=["CPUExecutionProvider"],
    sess_options=ort.SessionOptions()
)

session.set_providers(["CPUExecutionProvider"], [{
    "intra_op_num_threads": 4,
    "inter_op_num_threads": 1
}])
