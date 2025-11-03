#!/usr/bin/env python3

import grpc
import sys
import os

# Add the generated code to the path
sys.path.append(os.path.join(os.path.dirname(__file__), 'genproto'))

import demo_pb2
import demo_pb2_grpc

def run():
    # Create a channel to the server
    channel = grpc.insecure_channel('localhost:9555')
    
    # Create a stub (client)
    stub = demo_pb2_grpc.AdServiceStub(channel)
    
    # Create a request
    request = demo_pb2.AdRequest(context_keys=["camera"])
    
    try:
        # Make the call
        response = stub.GetAds(request)
        print("AdService is running and responding!")
        print(f"Received {len(response.ads)} ads:")
        for ad in response.ads:
            print(f"- {ad.text} (Redirect URL: {ad.redirect_url})")
    except grpc.RpcError as e:
        print(f"Failed to connect to AdService: {e.code()} - {e.details()}")
        return False
    
    return True

if __name__ == '__main__':
    success = run()
    sys.exit(0 if success else 1)
